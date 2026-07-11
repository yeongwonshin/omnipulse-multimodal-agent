from app.schemas import Evidence, RiskLevel

RISK_KEYWORDS = [
    "risk",
    "urgent",
    "danger",
    "accident",
    "damage",
    "explosion",
    "fire",
    "injury",
    "personal data",
    "illegal",
    "위험",
    "긴급",
    "사고",
    "파손",
    "폭발",
    "화재",
    "부상",
    "개인정보",
    "불법",
]


def score_risk(evidence: list[Evidence]) -> tuple[RiskLevel, float]:
    if not evidence:
        return RiskLevel.low, 0.25

    joined = " ".join(item.claim for item in evidence).casefold()
    keyword_hits = sum(1 for keyword in RISK_KEYWORDS if keyword in joined)
    avg_conf = sum(item.confidence for item in evidence) / len(evidence)
    raw = min(0.99, 0.28 + keyword_hits * 0.16 + avg_conf * 0.28)

    if raw >= 0.90:
        return RiskLevel.critical, raw
    if raw >= 0.72:
        return RiskLevel.high, raw
    if raw >= 0.50:
        return RiskLevel.medium, raw
    return RiskLevel.low, raw
