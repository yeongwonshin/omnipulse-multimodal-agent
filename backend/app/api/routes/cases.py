from fastapi import APIRouter, HTTPException, Query
from app.schemas import CaseListResponse, CaseRecord
from app.services.repository import repo

router = APIRouter(prefix="/v1/cases", tags=["cases"])


@router.get("", response_model=CaseListResponse)
def list_cases(tenant_id: str | None = Query(default=None)) -> CaseListResponse:
    items = repo.list(tenant_id=tenant_id)
    return CaseListResponse(items=items, total=len(items))


@router.get("/{case_id}", response_model=CaseRecord)
def get_case(case_id: str) -> CaseRecord:
    case = repo.get(case_id)
    if not case:
        raise HTTPException(status_code=404, detail="Case not found")
    return case
