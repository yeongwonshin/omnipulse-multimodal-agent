from datetime import datetime, timezone
from fastapi import APIRouter, HTTPException
from app.schemas import CaseRecord, CaseStatus
from app.services.agent_orchestrator import AgentOrchestrator
from app.services.repository import repo

router = APIRouter(prefix="/v1/agents", tags=["agents"])
orchestrator = AgentOrchestrator()


@router.post("/{case_id}/run", response_model=CaseRecord)
def rerun_agent(case_id: str) -> CaseRecord:
    case = repo.get(case_id)
    if not case:
        raise HTTPException(status_code=404, detail="Case not found")
    evidence = case.agent_plan.evidence if case.agent_plan else []
    case.agent_plan = orchestrator.run(case.tenant_id, case.title, case.artifacts, evidence)
    case.status = CaseStatus.awaiting_review if case.agent_plan.requires_human_review else CaseStatus.ready
    case.updated_at = datetime.now(timezone.utc)
    case.audit_trail.append({"event": "agent.rerun", "at": case.updated_at.isoformat()})
    return repo.update(case)
