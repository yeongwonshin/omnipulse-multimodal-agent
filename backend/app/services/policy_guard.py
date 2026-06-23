from app.core.security import mask_pii


class PolicyGuard:
    def inspect_text(self, text: str) -> tuple[str, list[str]]:
        result = mask_pii(text)
        notes = []
        if result.pii_types:
            notes.append(f"PII masked before downstream processing: {', '.join(result.pii_types)}")
        if any(keyword in text for keyword in ["주민등록번호", "계좌", "비밀번호"]):
            notes.append("민감정보 가능성이 있어 Human Review를 권장합니다.")
        return result.text, notes

    def require_human_review(self, risk_score: float, policy_notes: list[str]) -> bool:
        return risk_score >= 0.72 or bool(policy_notes)
