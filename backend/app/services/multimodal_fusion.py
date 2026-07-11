from app.schemas import Artifact, Evidence


class MultimodalFusionService:
    def fuse(self, artifacts: list[Artifact], evidence: list[Evidence]) -> list[Evidence]:
        """Combine modality-level observations into case-level evidence."""
        if len({item.modality for item in evidence}) >= 2:
            evidence.append(
                Evidence(
                    modality="fusion",
                    claim=(
                        "Related signals were corroborated across multiple input "
                        "modalities for this case."
                    ),
                    confidence=0.79,
                    source_span="cross-modal-consistency",
                )
            )
        if artifacts:
            evidence.append(
                Evidence(
                    modality="system",
                    claim=(
                        f"{len(artifacts)} input artifact(s) were consolidated into one "
                        "operational case."
                    ),
                    confidence=0.96,
                    source_span="artifact-count",
                )
            )
        return evidence
