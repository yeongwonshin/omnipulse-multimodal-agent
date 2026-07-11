from app.schemas import Evidence

RISK_TERMS = [
    "risk",
    "urgent",
    "danger",
    "accident",
    "damage",
    "illegal",
    "refund",
    "failure",
    "fire",
    "injury",
    "위험",
    "긴급",
    "사고",
    "파손",
    "불법",
    "환불",
    "장애",
    "화재",
    "부상",
]


def build_text_evidence(artifact_id: str, text: str) -> list[Evidence]:
    claims: list[Evidence] = []
    normalized = text.strip()
    if not normalized:
        return claims

    claims.append(
        Evidence(
            artifact_id=artifact_id,
            modality="text",
            claim=f"Submitted evidence summary: {normalized[:180]}",
            confidence=0.88,
            source_span=normalized[:240],
        )
    )
    lowered = normalized.casefold()
    if any(keyword in lowered for keyword in RISK_TERMS):
        claims.append(
            Evidence(
                artifact_id=artifact_id,
                modality="text",
                claim=(
                    "The submitted content includes language associated with urgency or "
                    "operational risk."
                ),
                confidence=0.81,
                source_span="risk-keyword-match",
            )
        )
    return claims
