from fastapi import APIRouter, HTTPException, Query

from app.schemas import CaseListResponse, CaseRecord, CaseStatus, RiskLevel
from app.services.repository import repo

router = APIRouter(prefix="/v1/cases", tags=["cases"])


@router.get("", response_model=CaseListResponse)
def list_cases(
    tenant_id: str | None = Query(default=None),
    search: str | None = Query(default=None, min_length=1, max_length=200),
    status: CaseStatus | None = Query(default=None),
    risk_level: RiskLevel | None = Query(default=None),
) -> CaseListResponse:
    items = repo.list(tenant_id=tenant_id)

    if search:
        term = search.casefold()
        items = [
            item
            for item in items
            if term in item.title.casefold()
            or term in item.source.casefold()
            or term in item.id.casefold()
        ]
    if status:
        items = [item for item in items if item.status == status]
    if risk_level:
        items = [
            item
            for item in items
            if item.agent_plan and item.agent_plan.risk_level == risk_level
        ]

    return CaseListResponse(items=items, total=len(items))


@router.get("/{case_id}", response_model=CaseRecord)
def get_case(case_id: str) -> CaseRecord:
    case = repo.get(case_id)
    if not case:
        raise HTTPException(status_code=404, detail="Case not found")
    return case
