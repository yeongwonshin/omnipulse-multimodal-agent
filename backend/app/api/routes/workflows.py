from datetime import datetime, timezone

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.schemas import CaseRecord, CaseStatus
from app.services.repository import repo

router = APIRouter(prefix="/v1/workflows", tags=["workflows"])


class ApprovalRequest(BaseModel):
    approved_by: str = Field(min_length=1, max_length=200)
    note: str | None = Field(default=None, max_length=1000)


class CloseRequest(BaseModel):
    closed_by: str = Field(min_length=1, max_length=200)
    note: str | None = Field(default=None, max_length=1000)


@router.post("/{case_id}/approve", response_model=CaseRecord)
def approve_workflow(case_id: str, payload: ApprovalRequest) -> CaseRecord:
    case = repo.get(case_id)
    if not case:
        raise HTTPException(status_code=404, detail="Case not found")
    if case.status == CaseStatus.closed:
        raise HTTPException(status_code=409, detail="Closed cases cannot be approved")
    if not case.agent_plan:
        raise HTTPException(status_code=409, detail="The case has no agent plan to approve")

    approval_steps = {"Send urgent alert", "Approve response delivery"}
    for step in case.agent_plan.workflow_steps:
        if step.name in approval_steps and step.status == "PENDING":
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


@router.post("/{case_id}/close", response_model=CaseRecord)
def close_workflow(case_id: str, payload: CloseRequest) -> CaseRecord:
    case = repo.get(case_id)
    if not case:
        raise HTTPException(status_code=404, detail="Case not found")
    if case.status == CaseStatus.closed:
        return case
    if not case.agent_plan:
        raise HTTPException(status_code=409, detail="The case has no workflow to close")

    for step in case.agent_plan.workflow_steps:
        if step.status in {"PENDING", "APPROVED"}:
            step.status = "COMPLETED"

    case.status = CaseStatus.closed
    case.updated_at = datetime.now(timezone.utc)
    case.audit_trail.append(
        {
            "event": "workflow.closed",
            "closed_by": payload.closed_by,
            "note": payload.note,
            "at": case.updated_at.isoformat(),
        }
    )
    return repo.update(case)
