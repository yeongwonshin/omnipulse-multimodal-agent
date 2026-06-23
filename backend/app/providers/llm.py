from dataclasses import dataclass


@dataclass
class LLMResponse:
    text: str
    confidence: float
    model: str


class MockLLMProvider:
    def complete(self, system: str, prompt: str) -> LLMResponse:
        risk_hint = "긴급" if any(word in prompt for word in ["위험", "긴급", "파손", "사고"]) else "일반"
        text = (
            f"[{risk_hint} 케이스 분석]\n"
            "입력된 영상·음성·텍스트 근거를 종합하면 담당 부서 검토와 현장 확인이 필요합니다. "
            "민감정보는 비식별화한 뒤 답변 초안을 제공하고, 고위험 항목은 승인 큐로 전달해야 합니다."
        )
        return LLMResponse(text=text, confidence=0.84, model="mock-commercial-agent")
