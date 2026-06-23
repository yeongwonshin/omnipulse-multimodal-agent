from datetime import datetime, timezone
from fastapi import UploadFile
from app.providers.asr import MockASRProvider
from app.providers.storage import LocalObjectStorage
from app.providers.vision import MockVisionProvider
from app.schemas import Artifact, CaseRecord, CaseStatus
from app.services.agent_orchestrator import AgentOrchestrator
from app.services.evidence import build_text_evidence
from app.services.multimodal_fusion import MultimodalFusionService
from app.services.policy_guard import PolicyGuard


class IngestionService:
    def __init__(self) -> None:
        self.storage = LocalObjectStorage()
        self.asr = MockASRProvider()
        self.vision = MockVisionProvider()
        self.policy = PolicyGuard()
        self.fusion = MultimodalFusionService()
        self.orchestrator = AgentOrchestrator()

    async def create_text_case(self, tenant_id: str, source: str, title: str, text: str) -> CaseRecord:
        masked_text, policy_notes = self.policy.inspect_text(text)
        case = CaseRecord(tenant_id=tenant_id, source=source, title=title, status=CaseStatus.analyzing)
        artifact = Artifact(
            case_id=case.id,
            artifact_type="text",
            filename=None,
            text_preview=masked_text[:500],
            metadata={"policy_notes": policy_notes},
        )
        case.artifacts.append(artifact)
        evidence = build_text_evidence(artifact.id, masked_text)
        evidence = self.fusion.fuse(case.artifacts, evidence)
        case.agent_plan = self.orchestrator.run(tenant_id, title, case.artifacts, evidence)
        case.status = CaseStatus.awaiting_review if case.agent_plan.requires_human_review else CaseStatus.ready
        case.updated_at = datetime.now(timezone.utc)
        case.audit_trail.extend(
            [
                {"event": "case.created", "source": source},
                {"event": "text.masked", "notes": policy_notes},
                {"event": "agent.plan.generated", "risk_level": case.agent_plan.risk_level},
            ]
        )
        return case

    async def create_file_case(
        self,
        tenant_id: str,
        source: str,
        title: str,
        text: str | None,
        files: list[UploadFile],
    ) -> CaseRecord:
        base_text = text or ""
        masked_text, policy_notes = self.policy.inspect_text(base_text)
        case = CaseRecord(tenant_id=tenant_id, source=source, title=title, status=CaseStatus.analyzing)
        evidence = []

        if masked_text:
            text_artifact = Artifact(
                case_id=case.id,
                artifact_type="text",
                text_preview=masked_text[:500],
                metadata={"policy_notes": policy_notes},
            )
            case.artifacts.append(text_artifact)
            evidence.extend(build_text_evidence(text_artifact.id, masked_text))

        for upload in files:
            data = await upload.read()
            stored = self.storage.put_bytes(tenant_id, case.id, upload.filename or "upload.bin", data)
            content_type = upload.content_type or "application/octet-stream"
            artifact_type = self._infer_artifact_type(content_type, upload.filename or "")
            artifact = Artifact(
                case_id=case.id,
                artifact_type=artifact_type,
                filename=upload.filename,
                metadata={
                    "content_type": content_type,
                    "storage_uri": stored.uri,
                    "sha256": stored.sha256,
                    "size_bytes": stored.size_bytes,
                },
            )
            case.artifacts.append(artifact)

            if artifact_type == "audio":
                result = self.asr.transcribe(upload.filename or "audio", data)
                evidence.append(
                    build_text_evidence(artifact.id, result.transcript)[0]
                )
            elif artifact_type in {"image", "video"}:
                result = self.vision.analyze_media(upload.filename or "media", data)
                evidence.append(
                    build_text_evidence(artifact.id, result.caption)[0]
                )
            else:
                preview = data[:1500].decode("utf-8", errors="ignore")
                if preview:
                    evidence.extend(build_text_evidence(artifact.id, preview))

        evidence = self.fusion.fuse(case.artifacts, evidence)
        case.agent_plan = self.orchestrator.run(tenant_id, title, case.artifacts, evidence)
        case.status = CaseStatus.awaiting_review if case.agent_plan.requires_human_review else CaseStatus.ready
        case.updated_at = datetime.now(timezone.utc)
        case.audit_trail.extend(
            [
                {"event": "case.created", "source": source},
                {"event": "media.uploaded", "count": len(files)},
                {"event": "agent.plan.generated", "risk_level": case.agent_plan.risk_level},
            ]
        )
        return case

    def _infer_artifact_type(self, content_type: str, filename: str) -> str:
        lowered = f"{content_type} {filename}".lower()
        if "audio" in lowered or lowered.endswith((".mp3", ".wav", ".m4a")):
            return "audio"
        if "video" in lowered or lowered.endswith((".mp4", ".mov", ".avi")):
            return "video"
        if "image" in lowered or lowered.endswith((".png", ".jpg", ".jpeg", ".webp")):
            return "image"
        if "pdf" in lowered or lowered.endswith(".pdf"):
            return "document"
        return "document"
