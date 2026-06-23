import { useEffect, useMemo, useState } from 'react';
import { Activity, AlertTriangle, Bot, FileText, ShieldCheck, UploadCloud, Workflow } from 'lucide-react';
import { CaseRecord, createTextCase, listCases } from './api';

const demoText = '사거리 도로가 파손되어 보행자와 차량이 위험합니다. 통화 녹취와 영상도 함께 확인이 필요합니다.';

function Badge({ children, tone }: { children: string; tone?: 'high' | 'medium' | 'low' }) {
  return <span className={`badge ${tone || 'low'}`}>{children}</span>;
}

function App() {
  const [cases, setCases] = useState<CaseRecord[]>([]);
  const [title, setTitle] = useState('도로 파손 및 보행자 위험 민원');
  const [text, setText] = useState(demoText);
  const [loading, setLoading] = useState(false);
  const selected = cases[0];

  async function refresh() {
    setCases(await listCases());
  }

  async function submit() {
    setLoading(true);
    try {
      const created = await createTextCase({
        tenant_id: 'demo-public-agency',
        source: 'operator-dashboard',
        title,
        text,
      });
      setCases([created, ...cases]);
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    refresh().catch(() => undefined);
  }, []);

  const kpis = useMemo(() => {
    const total = cases.length;
    const review = cases.filter((c) => c.agent_plan?.requires_human_review).length;
    const high = cases.filter((c) => ['HIGH', 'CRITICAL'].includes(c.agent_plan?.risk_level || '')).length;
    return { total, review, high };
  }, [cases]);

  return (
    <main>
      <section className="hero">
        <div>
          <p className="eyebrow">Commercial Multimodal Agent Platform</p>
          <h1>OmniPulse</h1>
          <p className="subtitle">영상·음성·텍스트를 하나의 업무 케이스로 이해하고, 근거 기반 판단과 워크플로 실행까지 연결합니다.</p>
        </div>
        <div className="heroCard">
          <Bot size={34} />
          <b>Agent Orchestrator</b>
          <span>ASR · Vision · OCR · RAG · Policy Guard · Workflow</span>
        </div>
      </section>

      <section className="kpis">
        <div><Activity /><span>총 케이스</span><b>{kpis.total}</b></div>
        <div><AlertTriangle /><span>고위험</span><b>{kpis.high}</b></div>
        <div><ShieldCheck /><span>검수 필요</span><b>{kpis.review}</b></div>
      </section>

      <section className="grid">
        <div className="panel">
          <h2><UploadCloud /> 멀티모달 케이스 생성</h2>
          <label>제목</label>
          <input value={title} onChange={(e) => setTitle(e.target.value)} />
          <label>텍스트/녹취/영상 설명</label>
          <textarea value={text} onChange={(e) => setText(e.target.value)} />
          <button onClick={submit} disabled={loading}>{loading ? '분석 중...' : 'Agent 분석 실행'}</button>
          <p className="hint">파일 업로드 API도 준비되어 있습니다. 운영 UI에서는 영상/음성/문서 업로드 컴포넌트를 붙이면 됩니다.</p>
        </div>

        <div className="panel">
          <h2><FileText /> 케이스 목록</h2>
          <div className="caseList">
            {cases.map((item) => (
              <div key={item.id} className="caseItem">
                <b>{item.title}</b>
                <span>{item.source} · {item.status}</span>
                <Badge tone={item.agent_plan?.risk_level === 'HIGH' || item.agent_plan?.risk_level === 'CRITICAL' ? 'high' : 'medium'}>
                  {item.agent_plan?.risk_level || 'RECEIVED'}
                </Badge>
              </div>
            ))}
            {!cases.length && <p className="empty">아직 케이스가 없습니다. 왼쪽에서 샘플을 실행하세요.</p>}
          </div>
        </div>
      </section>

      {selected?.agent_plan && (
        <section className="detail">
          <div className="panel wide">
            <h2><Bot /> Agent 판단 결과</h2>
            <p className="summary">{selected.agent_plan.case_summary}</p>
            <div className="chips">
              <Badge tone="high">Risk: {selected.agent_plan.risk_level}</Badge>
              <Badge tone="medium">Confidence: {Math.round(selected.agent_plan.confidence * 100)}%</Badge>
              <Badge tone="low">Review: {selected.agent_plan.requires_human_review ? 'Required' : 'Optional'}</Badge>
            </div>
          </div>

          <div className="panel">
            <h2><Workflow /> 추천 액션</h2>
            {selected.agent_plan.recommended_actions.map((a) => (
              <div className="action" key={a.title}>
                <b>{a.title}</b>
                <span>{a.rationale}</span>
              </div>
            ))}
          </div>

          <div className="panel">
            <h2><ShieldCheck /> Evidence Graph</h2>
            {selected.agent_plan.evidence.map((e, idx) => (
              <div className="evidence" key={`${e.claim}-${idx}`}>
                <b>{e.modality}</b>
                <span>{e.claim}</span>
                <small>{Math.round(e.confidence * 100)}%</small>
              </div>
            ))}
          </div>
        </section>
      )}
    </main>
  );
}

export default App;
