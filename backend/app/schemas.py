from datetime import datetime, timezone
from enum import Enum
from typing import Any
from uuid import uuid4
from pydantic import BaseModel, Field


class RiskLevel(str, Enum):
    low = "LOW"
    medium = "MEDIUM"
    high = "HIGH"
    critical = "CRITICAL"


class CaseStatus(str, Enum):
    received = "RECEIVED"
    analyzing = "ANALYZING"
    awaiting_review = "AWAITING_REVIEW"
    ready = "READY"
    closed = "CLOSED"


class TextIntakeRequest(BaseModel):
    tenant_id: str = Field(default="demo-public-agency")
    source: str = Field(default="manual")
    title: str
    text: str


class Artifact(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid4()))
    case_id: str
    artifact_type: str
    filename: str | None = None
    text_preview: str | None = None
    metadata: dict[str, Any] = Field(default_factory=dict)


class Evidence(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid4()))
    artifact_id: str | None = None
    modality: str
    claim: str
    confidence: float = Field(ge=0, le=1)
    source_span: str | None = None
    time_start_ms: int | None = None
    time_end_ms: int | None = None


class RecommendedAction(BaseModel):
    action_type: str
    title: str
    rationale: str
    assignee_group: str | None = None
    priority: int = Field(ge=1, le=5)
    auto_executable: bool = False


class WorkflowStep(BaseModel):
    step_id: str = Field(default_factory=lambda: str(uuid4()))
    name: str
    owner: str
    status: str = "PENDING"
    due_hours: int | None = None


class AgentPlan(BaseModel):
    case_summary: str
    risk_level: RiskLevel
    confidence: float = Field(ge=0, le=1)
    requires_human_review: bool
    recommended_actions: list[RecommendedAction]
    workflow_steps: list[WorkflowStep]
    evidence: list[Evidence]
    answer_draft: str
    policy_notes: list[str] = Field(default_factory=list)


class CaseRecord(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid4()))
    tenant_id: str
    source: str
    title: str
    status: CaseStatus = CaseStatus.received
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    artifacts: list[Artifact] = Field(default_factory=list)
    agent_plan: AgentPlan | None = None
    audit_trail: list[dict[str, Any]] = Field(default_factory=list)


class CaseListResponse(BaseModel):
    items: list[CaseRecord]
    total: int


class HealthResponse(BaseModel):
    ok: bool
    service: str
    version: str
    providers: dict[str, str]
