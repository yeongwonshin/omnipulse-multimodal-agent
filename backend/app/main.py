from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.routes import agents, cases, intake, workflows
from app.core.config import get_settings
from app.core.logging import configure_logging
from app.schemas import HealthResponse

configure_logging()
settings = get_settings()

app = FastAPI(
    title=settings.app_name,
    version="0.1.0",
    description="Commercial-grade multimodal agent service for video, audio, and text workflows.",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origin_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(intake.router)
app.include_router(cases.router)
app.include_router(agents.router)
app.include_router(workflows.router)


@app.get("/health", response_model=HealthResponse)
def health() -> HealthResponse:
    return HealthResponse(
        ok=True,
        service=settings.app_name,
        version="0.1.0",
        providers={
            "llm": settings.llm_provider,
            "asr": settings.asr_provider,
            "vision": settings.vision_provider,
            "vector": settings.vector_provider,
        },
    )
