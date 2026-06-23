const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8080';

export type CaseRecord = {
  id: string;
  tenant_id: string;
  source: string;
  title: string;
  status: string;
  created_at: string;
  artifacts: Array<{ id: string; artifact_type: string; filename?: string; text_preview?: string }>;
  agent_plan?: {
    case_summary: string;
    risk_level: string;
    confidence: number;
    requires_human_review: boolean;
    answer_draft: string;
    policy_notes: string[];
    recommended_actions: Array<{ title: string; rationale: string; priority: number; action_type: string }>;
    evidence: Array<{ modality: string; claim: string; confidence: number }>;
    workflow_steps: Array<{ name: string; owner: string; status: string; due_hours?: number }>;
  };
};

export async function createTextCase(payload: {
  tenant_id: string;
  source: string;
  title: string;
  text: string;
}): Promise<CaseRecord> {
  const res = await fetch(`${API_BASE_URL}/v1/intake/text`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(payload),
  });
  if (!res.ok) throw new Error(await res.text());
  return res.json();
}

export async function listCases(): Promise<CaseRecord[]> {
  const res = await fetch(`${API_BASE_URL}/v1/cases`);
  if (!res.ok) throw new Error(await res.text());
  const body = await res.json();
  return body.items;
}
