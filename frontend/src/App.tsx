import { DragEvent, ReactNode, useEffect, useMemo, useRef, useState } from 'react';
import {
  Activity,
  AlertTriangle,
  Bot,
  CheckCircle2,
  Download,
  FileAudio,
  FileImage,
  FileText,
  FileVideo,
  FolderOpen,
  Loader2,
  RefreshCw,
  Search,
  ShieldCheck,
  UploadCloud,
  Workflow,
  X,
} from 'lucide-react';
import {
  approveWorkflow,
  CaseRecord,
  closeWorkflow,
  createFileCase,
  createTextCase,
  listCases,
  rerunAgent,
  RiskLevel,
} from './api';

const defaultText =
  'A damaged section of road near a busy intersection is creating a safety risk for pedestrians and vehicles. Please review the attached evidence and coordinate a response.';
const tenantId = 'demo-public-agency';

type BadgeTone = 'critical' | 'high' | 'medium' | 'low' | 'neutral';

function Badge({ children, tone = 'neutral' }: { children: ReactNode; tone?: BadgeTone }) {
  return <span className={`badge ${tone}`}>{children}</span>;
}

function riskTone(risk?: string): BadgeTone {
  if (risk === 'CRITICAL') return 'critical';
  if (risk === 'HIGH') return 'high';
  if (risk === 'MEDIUM') return 'medium';
  if (risk === 'LOW') return 'low';
  return 'neutral';
}

function formatDate(value: string) {
  return new Intl.DateTimeFormat(undefined, {
    dateStyle: 'medium',
    timeStyle: 'short',
  }).format(new Date(value));
}

function fileIcon(file: File | { artifact_type: string }) {
  const type = 'type' in file ? file.type : file.artifact_type;
  if (type.includes('audio')) return <FileAudio size={18} />;
  if (type.includes('video')) return <FileVideo size={18} />;
  if (type.includes('image')) return <FileImage size={18} />;
  return <FileText size={18} />;
}

function App() {
  const [cases, setCases] = useState<CaseRecord[]>([]);
  const [selectedCaseId, setSelectedCaseId] = useState<string>();
  const [title, setTitle] = useState('Road damage and pedestrian safety report');
  const [text, setText] = useState(defaultText);
  const [files, setFiles] = useState<File[]>([]);
  const [query, setQuery] = useState('');
  const [riskFilter, setRiskFilter] = useState<'ALL' | RiskLevel>('ALL');
  const [busyAction, setBusyAction] = useState<string>();
  const [error, setError] = useState<string>();
  const [notice, setNotice] = useState<string>();
  const fileInputRef = useRef<HTMLInputElement>(null);

  const selected = cases.find((item) => item.id === selectedCaseId) || cases[0];

  async function refresh(preferredId?: string) {
    setBusyAction('refresh');
    setError(undefined);
    try {
      const items = await listCases({ tenantId });
      setCases(items);
      setSelectedCaseId(preferredId || selectedCaseId || items[0]?.id);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Unable to load cases.');
    } finally {
      setBusyAction(undefined);
    }
  }

  function updateCase(updated: CaseRecord) {
    setCases((current) => {
      const exists = current.some((item) => item.id === updated.id);
      return exists
        ? current.map((item) => (item.id === updated.id ? updated : item))
        : [updated, ...current];
    });
    setSelectedCaseId(updated.id);
  }

  async function submit() {
    if (!title.trim()) {
      setError('Enter a case title before starting analysis.');
      return;
    }
    if (!text.trim() && files.length === 0) {
      setError('Add a description or at least one supporting file.');
      return;
    }

    setBusyAction('create');
    setError(undefined);
    setNotice(undefined);
    try {
      const payload = {
        tenant_id: tenantId,
        source: 'operations-dashboard',
        title: title.trim(),
        text: text.trim(),
      };
      const created = files.length
        ? await createFileCase({ ...payload, files })
        : await createTextCase(payload);
      updateCase(created);
      setFiles([]);
      setNotice('Case analyzed successfully. The results are ready for review.');
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Unable to analyze the case.');
    } finally {
      setBusyAction(undefined);
    }
  }

  async function runCaseAction(action: 'rerun' | 'approve' | 'close') {
    if (!selected) return;
    setBusyAction(action);
    setError(undefined);
    setNotice(undefined);
    try {
      const updated =
        action === 'rerun'
          ? await rerunAgent(selected.id)
          : action === 'approve'
            ? await approveWorkflow(selected.id)
            : await closeWorkflow(selected.id);
      updateCase(updated);
      setNotice(
        action === 'rerun'
          ? 'Analysis refreshed with the latest case evidence.'
          : action === 'approve'
            ? 'Workflow approved and released for action.'
            : 'Case closed and workflow steps marked complete.',
      );
    } catch (err) {
      setError(err instanceof Error ? err.message : 'The requested action could not be completed.');
    } finally {
      setBusyAction(undefined);
    }
  }

  function addFiles(incoming: File[]) {
    setFiles((current) => {
      const known = new Set(current.map((file) => `${file.name}-${file.size}-${file.lastModified}`));
      return [
        ...current,
        ...incoming.filter((file) => !known.has(`${file.name}-${file.size}-${file.lastModified}`)),
      ];
    });
  }

  function handleDrop(event: DragEvent<HTMLDivElement>) {
    event.preventDefault();
    addFiles(Array.from(event.dataTransfer.files));
  }

  function downloadReport() {
    if (!selected) return;
    const blob = new Blob([JSON.stringify(selected, null, 2)], { type: 'application/json' });
    const url = URL.createObjectURL(blob);
    const anchor = document.createElement('a');
    anchor.href = url;
    anchor.download = `omnipulse-${selected.id}.json`;
    anchor.click();
    URL.revokeObjectURL(url);
  }

  useEffect(() => {
    refresh().catch(() => undefined);
    // Initial load only; refresh manages the active selection after that.
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  const kpis = useMemo(() => {
    const highRisk = cases.filter((item) =>
      ['HIGH', 'CRITICAL'].includes(item.agent_plan?.risk_level || ''),
    ).length;
    const review = cases.filter((item) => item.status === 'AWAITING_REVIEW').length;
    const closed = cases.filter((item) => item.status === 'CLOSED').length;
    return { total: cases.length, highRisk, review, closed };
  }, [cases]);

  const filteredCases = useMemo(() => {
    const normalizedQuery = query.trim().toLowerCase();
    return cases.filter((item) => {
      const matchesQuery =
        !normalizedQuery ||
        item.title.toLowerCase().includes(normalizedQuery) ||
        item.source.toLowerCase().includes(normalizedQuery) ||
        item.id.toLowerCase().includes(normalizedQuery);
      const matchesRisk = riskFilter === 'ALL' || item.agent_plan?.risk_level === riskFilter;
      return matchesQuery && matchesRisk;
    });
  }, [cases, query, riskFilter]);

  return (
    <main>
      <section className="hero">
        <div>
          <p className="eyebrow">Multimodal operations intelligence</p>
          <h1>OmniPulse</h1>
          <p className="subtitle">
            Turn text, documents, audio, images, and video into evidence-backed decisions,
            prioritized actions, and review-ready workflows.
          </p>
          <div className="heroFeatures">
            <span><ShieldCheck size={16} /> Evidence grounded</span>
            <span><Workflow size={16} /> Workflow ready</span>
            <span><Bot size={16} /> Human supervised</span>
          </div>
        </div>
        <div className="heroCard">
          <Bot size={34} />
          <b>Unified case intelligence</b>
          <span>Ingest · Understand · Assess · Route · Resolve</span>
        </div>
      </section>

      <section className="kpis" aria-label="Case overview">
        <div><Activity /><span>Total cases</span><b>{kpis.total}</b></div>
        <div><AlertTriangle /><span>High risk</span><b>{kpis.highRisk}</b></div>
        <div><ShieldCheck /><span>Awaiting review</span><b>{kpis.review}</b></div>
        <div><CheckCircle2 /><span>Closed</span><b>{kpis.closed}</b></div>
      </section>

      {(error || notice) && (
        <div className={`message ${error ? 'error' : 'success'}`} role="status">
          {error || notice}
          <button className="iconButton" onClick={() => { setError(undefined); setNotice(undefined); }} aria-label="Dismiss message">
            <X size={17} />
          </button>
        </div>
      )}

      <section className="workspace">
        <div className="panel intakePanel">
          <div className="panelHeading">
            <div>
              <p className="sectionLabel">New case</p>
              <h2><UploadCloud /> Analyze evidence</h2>
            </div>
          </div>

          <label htmlFor="case-title">Case title</label>
          <input
            id="case-title"
            value={title}
            onChange={(event) => setTitle(event.target.value)}
            placeholder="Describe the issue in one line"
          />

          <label htmlFor="case-description">Description or transcript</label>
          <textarea
            id="case-description"
            value={text}
            onChange={(event) => setText(event.target.value)}
            placeholder="Add context, observations, transcript text, or the requested outcome"
          />

          <label>Supporting files</label>
          <div
            className="dropzone"
            onDragOver={(event) => event.preventDefault()}
            onDrop={handleDrop}
            onClick={() => fileInputRef.current?.click()}
            role="button"
            tabIndex={0}
            onKeyDown={(event) => {
              if (event.key === 'Enter' || event.key === ' ') fileInputRef.current?.click();
            }}
          >
            <UploadCloud size={28} />
            <b>Drop files here or browse</b>
            <span>Documents, images, audio, and video can be analyzed together.</span>
            <input
              ref={fileInputRef}
              className="hiddenInput"
              type="file"
              multiple
              accept=".txt,.md,.pdf,.doc,.docx,.png,.jpg,.jpeg,.webp,.mp3,.wav,.m4a,.mp4,.mov,.avi"
              onChange={(event) => addFiles(Array.from(event.target.files || []))}
            />
          </div>

          {files.length > 0 && (
            <div className="selectedFiles">
              {files.map((file) => (
                <div className="fileChip" key={`${file.name}-${file.size}-${file.lastModified}`}>
                  {fileIcon(file)}
                  <span>{file.name}</span>
                  <small>{Math.max(1, Math.round(file.size / 1024))} KB</small>
                  <button
                    className="iconButton"
                    onClick={() => setFiles((current) => current.filter((item) => item !== file))}
                    aria-label={`Remove ${file.name}`}
                  >
                    <X size={15} />
                  </button>
                </div>
              ))}
            </div>
          )}

          <button className="primaryButton" onClick={submit} disabled={Boolean(busyAction)}>
            {busyAction === 'create' ? <Loader2 className="spin" size={18} /> : <Bot size={18} />}
            {busyAction === 'create' ? 'Analyzing case...' : 'Analyze case'}
          </button>
        </div>

        <div className="panel casePanel">
          <div className="panelHeading">
            <div>
              <p className="sectionLabel">Case workspace</p>
              <h2><FolderOpen /> Cases</h2>
            </div>
            <button className="iconButton bordered" onClick={() => refresh()} disabled={Boolean(busyAction)} aria-label="Refresh cases">
              <RefreshCw className={busyAction === 'refresh' ? 'spin' : ''} size={18} />
            </button>
          </div>

          <div className="filters">
            <div className="searchBox">
              <Search size={17} />
              <input value={query} onChange={(event) => setQuery(event.target.value)} placeholder="Search cases" />
            </div>
            <select value={riskFilter} onChange={(event) => setRiskFilter(event.target.value as 'ALL' | RiskLevel)} aria-label="Filter by risk">
              <option value="ALL">All risks</option>
              <option value="CRITICAL">Critical</option>
              <option value="HIGH">High</option>
              <option value="MEDIUM">Medium</option>
              <option value="LOW">Low</option>
            </select>
          </div>

          <div className="caseList">
            {filteredCases.map((item) => (
              <button
                key={item.id}
                className={`caseItem ${selected?.id === item.id ? 'active' : ''}`}
                onClick={() => setSelectedCaseId(item.id)}
              >
                <div className="caseItemTop">
                  <b>{item.title}</b>
                  <Badge tone={riskTone(item.agent_plan?.risk_level)}>{item.agent_plan?.risk_level || 'RECEIVED'}</Badge>
                </div>
                <span>{formatDate(item.created_at)} · {item.source}</span>
                <div className="caseMeta">
                  <small>{item.artifacts.length} artifact{item.artifacts.length === 1 ? '' : 's'}</small>
                  <small>{item.status.replaceAll('_', ' ')}</small>
                </div>
              </button>
            ))}
            {!filteredCases.length && (
              <div className="emptyState">
                <FolderOpen size={30} />
                <b>No matching cases</b>
                <span>Create a case or adjust the search filters.</span>
              </div>
            )}
          </div>
        </div>
      </section>

      {selected && (
        <section className="detailSection">
          <div className="detailHeader panel">
            <div>
              <p className="sectionLabel">Selected case</p>
              <h2>{selected.title}</h2>
              <p className="muted">Created {formatDate(selected.created_at)} · Updated {formatDate(selected.updated_at)}</p>
            </div>
            <div className="detailActions">
              <button className="secondaryButton" onClick={downloadReport}><Download size={17} /> Export JSON</button>
              <button className="secondaryButton" onClick={() => runCaseAction('rerun')} disabled={Boolean(busyAction)}>
                {busyAction === 'rerun' ? <Loader2 className="spin" size={17} /> : <RefreshCw size={17} />} Reanalyze
              </button>
              {selected.status === 'AWAITING_REVIEW' && (
                <button className="primaryButton compact" onClick={() => runCaseAction('approve')} disabled={Boolean(busyAction)}>
                  {busyAction === 'approve' ? <Loader2 className="spin" size={17} /> : <ShieldCheck size={17} />} Approve
                </button>
              )}
              {selected.status !== 'CLOSED' && (
                <button className="darkButton" onClick={() => runCaseAction('close')} disabled={Boolean(busyAction)}>
                  {busyAction === 'close' ? <Loader2 className="spin" size={17} /> : <CheckCircle2 size={17} />} Close case
                </button>
              )}
            </div>
          </div>

          {selected.agent_plan ? (
            <div className="detailGrid">
              <div className="panel wide resultOverview">
                <div>
                  <p className="sectionLabel">Decision summary</p>
                  <h2><Bot /> Agent assessment</h2>
                  <p className="summary">{selected.agent_plan.case_summary}</p>
                </div>
                <div className="scoreCard">
                  <Badge tone={riskTone(selected.agent_plan.risk_level)}>{selected.agent_plan.risk_level} RISK</Badge>
                  <strong>{Math.round(selected.agent_plan.confidence * 100)}%</strong>
                  <span>Decision confidence</span>
                  <small>{selected.agent_plan.requires_human_review ? 'Human review required' : 'Ready for action'}</small>
                </div>
              </div>

              <div className="panel">
                <p className="sectionLabel">Next best actions</p>
                <h2><Workflow /> Recommended actions</h2>
                <div className="stack">
                  {selected.agent_plan.recommended_actions.map((action) => (
                    <div className="actionCard" key={`${action.action_type}-${action.title}`}>
                      <div><b>{action.title}</b><Badge tone={action.priority >= 5 ? 'high' : 'neutral'}>P{action.priority}</Badge></div>
                      <span>{action.rationale}</span>
                      <small>{action.assignee_group || 'Unassigned'} · {action.auto_executable ? 'Automation eligible' : 'Review controlled'}</small>
                    </div>
                  ))}
                </div>
              </div>

              <div className="panel">
                <p className="sectionLabel">Source transparency</p>
                <h2><ShieldCheck /> Evidence</h2>
                <div className="stack scrollStack">
                  {selected.agent_plan.evidence.map((evidence) => (
                    <div className="evidenceCard" key={evidence.id}>
                      <div><Badge>{evidence.modality.toUpperCase()}</Badge><b>{Math.round(evidence.confidence * 100)}%</b></div>
                      <span>{evidence.claim}</span>
                      {evidence.source_span && <small>{evidence.source_span}</small>}
                    </div>
                  ))}
                </div>
              </div>

              <div className="panel">
                <p className="sectionLabel">Execution path</p>
                <h2><Workflow /> Workflow</h2>
                <div className="timeline">
                  {selected.agent_plan.workflow_steps.map((step, index) => (
                    <div className="timelineStep" key={step.step_id}>
                      <span className="stepIndex">{index + 1}</span>
                      <div>
                        <b>{step.name}</b>
                        <span>{step.owner} · {step.due_hours ? `Due in ${step.due_hours}h` : 'No deadline'}</span>
                      </div>
                      <Badge tone={step.status === 'COMPLETED' || step.status === 'APPROVED' ? 'low' : 'neutral'}>{step.status}</Badge>
                    </div>
                  ))}
                </div>
              </div>

              <div className="panel responsePanel">
                <p className="sectionLabel">Ready-to-use communication</p>
                <h2><FileText /> Response draft</h2>
                <p>{selected.agent_plan.answer_draft}</p>
                <button
                  className="secondaryButton"
                  onClick={() => navigator.clipboard.writeText(selected.agent_plan?.answer_draft || '')}
                >
                  Copy response
                </button>
              </div>

              <div className="panel">
                <p className="sectionLabel">Case inputs</p>
                <h2><FolderOpen /> Artifacts</h2>
                <div className="stack">
                  {selected.artifacts.map((artifact) => (
                    <div className="artifactCard" key={artifact.id}>
                      {fileIcon(artifact)}
                      <div>
                        <b>{artifact.filename || `${artifact.artifact_type} input`}</b>
                        <span>{artifact.artifact_type.toUpperCase()}</span>
                        {artifact.text_preview && <small>{artifact.text_preview}</small>}
                      </div>
                    </div>
                  ))}
                </div>
              </div>

              <div className="panel">
                <p className="sectionLabel">Governance</p>
                <h2><ShieldCheck /> Policy notes</h2>
                {selected.agent_plan.policy_notes.length ? (
                  <ul className="policyList">
                    {selected.agent_plan.policy_notes.map((note) => <li key={note}>{note}</li>)}
                  </ul>
                ) : <p className="muted">No policy exceptions were detected.</p>}
              </div>

              <div className="panel">
                <p className="sectionLabel">Traceability</p>
                <h2><Activity /> Audit trail</h2>
                <div className="auditList">
                  {[...selected.audit_trail].reverse().map((entry, index) => (
                    <div key={`${String(entry.event)}-${index}`}>
                      <b>{String(entry.event || 'case.event').replaceAll('.', ' ')}</b>
                      <span>{entry.at ? formatDate(String(entry.at)) : 'Recorded during processing'}</span>
                    </div>
                  ))}
                </div>
              </div>
            </div>
          ) : (
            <div className="panel emptyState"><Loader2 className="spin" /><b>Analysis is in progress</b></div>
          )}
        </section>
      )}
    </main>
  );
}

export default App;
