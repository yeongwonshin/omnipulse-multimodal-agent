from app.schemas import Evidence


def build_text_evidence(artifact_id: str, text: str) -> list[Evidence]:
    claims: list[Evidence] = []
    normalized = text.strip()
    if not normalized:
        return claims

    claims.append(
        Evidence(
            artifact_id=artifact_id,
            modality="text",
            claim=f"사용자 입력 요지: {normalized[:180]}",
            confidence=0.88,
            source_span=normalized[:240],
        )
    )
    if any(keyword in normalized for keyword in ["위험", "긴급", "사고", "파손", "불법", "환불", "장애"]):
        claims.append(
            Evidence(
                artifact_id=artifact_id,
                modality="text",
                claim="긴급성 또는 리스크를 시사하는 키워드가 포함되어 있습니다.",
                confidence=0.81,
                source_span="risk-keyword-match",
            )
        )
    return claims
