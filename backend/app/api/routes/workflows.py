from datetime import datetime, timezone
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.schemas import CaseRecord, CaseStatus
from app.services.repository import repo

router = APIRouter(prefix="/v1/workflows", tags=["workflows"])


class ApprovalRequest(BaseModel):
    approved_by: str
    note: str | None = None


@router.post("/{case_id}/approve", response_model=CaseRecord)
def approve_workflow(case_id: str, payload: ApprovalRequest) -> CaseRecord:
    case = repo.get(case_id)
    if not case:
        raise HTTPException(status_code=404, detail="Case not found")
    if case.agent_plan:
        for step in case.agent_plan.workflow_steps:
            if step.name in {"긴급 알림 발송", "답변 발송 승인"}:
                step.status = "APPROVED"
    case.status = CaseStatus.ready
    case.updated_at = datetime.now(timezone.utc)
    case.audit_trail.append(
        {
            "event": "workflow.approved",
            "approved_by": payload.approved_by,
            "note": payload.note,
            "at": case.updated_at.isoformat(),
        }
    )
    return repo.update(case)
