from app.schemas import Artifact, Evidence


class MultimodalFusionService:
    def fuse(self, artifacts: list[Artifact], evidence: list[Evidence]) -> list[Evidence]:
        """Create cross-modal evidence.

        This demo implementation keeps it deterministic. In production, this can align
        ASR segments, video keyframes, OCR spans, and text claims on a shared timeline.
        """
        if len({item.modality for item in evidence}) >= 2:
            evidence.append(
                Evidence(
                    modality="fusion",
                    claim="서로 다른 입력 모달리티에서 동일 케이스와 관련된 단서가 교차 확인되었습니다.",
                    confidence=0.79,
                    source_span="cross-modal-consistency",
                )
            )
        if artifacts:
            evidence.append(
                Evidence(
                    modality="system",
                    claim=f"총 {len(artifacts)}개의 입력 artifact가 하나의 업무 케이스로 통합되었습니다.",
                    confidence=0.96,
                    source_span="artifact-count",
                )
            )
        return evidence
