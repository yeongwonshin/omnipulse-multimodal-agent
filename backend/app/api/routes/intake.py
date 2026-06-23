from fastapi import APIRouter, File, Form, UploadFile
from app.schemas import CaseRecord, TextIntakeRequest
from app.services.ingestion import IngestionService
from app.services.repository import repo

router = APIRouter(prefix="/v1/intake", tags=["intake"])
service = IngestionService()


@router.post("/text", response_model=CaseRecord)
async def intake_text(payload: TextIntakeRequest) -> CaseRecord:
    case = await service.create_text_case(payload.tenant_id, payload.source, payload.title, payload.text)
    return repo.create(case)


@router.post("/files", response_model=CaseRecord)
async def intake_files(
    tenant_id: str = Form(...),
    source: str = Form("manual"),
    title: str = Form(...),
    text: str | None = Form(None),
    files: list[UploadFile] = File(default=[]),
) -> CaseRecord:
    case = await service.create_file_case(tenant_id, source, title, text, files)
    return repo.create(case)
