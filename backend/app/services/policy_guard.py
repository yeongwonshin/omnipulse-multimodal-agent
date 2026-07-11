from app.core.security import mask_pii


class PolicyGuard:
    def inspect_text(self, text: str) -> tuple[str, list[str]]:
        result = mask_pii(text)
        notes = []
        if result.pii_types:
            notes.append(f"PII masked before downstream processing: {', '.join(result.pii_types)}")
        sensitive_terms = [
            "national id",
            "social security",
            "bank account",
            "password",
            "주민등록번호",
            "계좌",
            "비밀번호",
        ]
        lowered = text.casefold()
        if any(keyword in lowered for keyword in sensitive_terms):
            notes.append("Potentially sensitive information detected; human review is required.")
        return result.text, notes

    def require_human_review(self, risk_score: float, policy_notes: list[str]) -> bool:
        return risk_score >= 0.72 or bool(policy_notes)
