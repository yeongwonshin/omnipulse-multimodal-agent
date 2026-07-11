const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8080';

export type RiskLevel = 'LOW' | 'MEDIUM' | 'HIGH' | 'CRITICAL';
export type CaseStatus = 'RECEIVED' | 'ANALYZING' | 'AWAITING_REVIEW' | 'READY' | 'CLOSED';

export type Artifact = {
  id: string;
  artifact_type: string;
  filename?: string;
  text_preview?: string;
  metadata?: Record<string, unknown>;
};

export type CaseRecord = {
  id: string;
  tenant_id: string;
  source: string;
  title: string;
  status: CaseStatus;
  created_at: string;
  updated_at: string;
  artifacts: Artifact[];
  audit_trail: Array<Record<string, unknown>>;
  agent_plan?: {
    case_summary: string;
    risk_level: RiskLevel;
    confidence: number;
    requires_human_review: boolean;
    answer_draft: string;
    policy_notes: string[];
    recommended_actions: Array<{
      title: string;
      rationale: string;
      priority: number;
      action_type: string;
      assignee_group?: string;
      auto_executable: boolean;
    }>;
    evidence: Array<{
      id: string;
      artifact_id?: string;
      modality: string;
      claim: string;
      confidence: number;
      source_span?: string;
    }>;
    workflow_steps: Array<{
      step_id: string;
      name: string;
      owner: string;
      status: string;
      due_hours?: number;
    }>;
  };
};

export type CaseFilters = {
  tenantId?: string;
  search?: string;
  status?: CaseStatus;
  riskLevel?: RiskLevel;
};

async function request<T>(path: string, options?: RequestInit): Promise<T> {
  const response = await fetch(`${API_BASE_URL}${path}`, options);
  if (!response.ok) {
    let message = `Request failed with status ${response.status}`;
    try {
      const payload = await response.json();
      message = payload.detail || payload.message || message;
    } catch {
      const text = await response.text();
      if (text) message = text;
    }
    throw new Error(message);
  }
  return response.json() as Promise<T>;
}

export async function createTextCase(payload: {
  tenant_id: string;
  source: string;
  title: string;
  text: string;
}): Promise<CaseRecord> {
  return request<CaseRecord>('/v1/intake/text', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(payload),
  });
}

export async function createFileCase(payload: {
  tenant_id: string;
  source: string;
  title: string;
  text: string;
  files: File[];
}): Promise<CaseRecord> {
  const formData = new FormData();
  formData.append('tenant_id', payload.tenant_id);
  formData.append('source', payload.source);
  formData.append('title', payload.title);
  if (payload.text.trim()) formData.append('text', payload.text.trim());
  payload.files.forEach((file) => formData.append('files', file));

  return request<CaseRecord>('/v1/intake/files', {
    method: 'POST',
    body: formData,
  });
}

export async function listCases(filters: CaseFilters = {}): Promise<CaseRecord[]> {
  const params = new URLSearchParams();
  if (filters.tenantId) params.set('tenant_id', filters.tenantId);
  if (filters.search) params.set('search', filters.search);
  if (filters.status) params.set('status', filters.status);
  if (filters.riskLevel) params.set('risk_level', filters.riskLevel);
  const query = params.toString();
  const body = await request<{ items: CaseRecord[] }>(`/v1/cases${query ? `?${query}` : ''}`);
  return body.items;
}

export function rerunAgent(caseId: string): Promise<CaseRecord> {
  return request<CaseRecord>(`/v1/agents/${caseId}/run`, { method: 'POST' });
}

export function approveWorkflow(
  caseId: string,
  approvedBy = 'Operations reviewer',
  note = 'Reviewed and approved in the OmniPulse dashboard.',
): Promise<CaseRecord> {
  return request<CaseRecord>(`/v1/workflows/${caseId}/approve`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ approved_by: approvedBy, note }),
  });
}

export function closeWorkflow(
  caseId: string,
  closedBy = 'Operations reviewer',
  note = 'Case completed in the OmniPulse dashboard.',
): Promise<CaseRecord> {
  return request<CaseRecord>(`/v1/workflows/${caseId}/close`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ closed_by: closedBy, note }),
  });
}
