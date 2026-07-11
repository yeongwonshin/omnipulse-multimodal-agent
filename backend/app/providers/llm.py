from dataclasses import dataclass


@dataclass
class LLMResponse:
    text: str
    confidence: float
    model: str


class MockLLMProvider:
    def complete(self, system: str, prompt: str) -> LLMResponse:
        urgent_terms = [
            "risk",
            "urgent",
            "danger",
            "damage",
            "accident",
            "fire",
            "injury",
            "위험",
            "긴급",
            "파손",
            "사고",
            "화재",
            "부상",
        ]
        urgent = any(term in prompt.casefold() for term in urgent_terms)
        label = "Priority case assessment" if urgent else "Standard case assessment"
        text = (
            f"[{label}]\n"
            "The submitted evidence has been consolidated into a single operational case. "
            "The available signals support coordinated review, accountable ownership, and a "
            "documented response. Sensitive information is protected before downstream processing, "
            "and higher-risk decisions remain subject to human approval."
        )
        return LLMResponse(text=text, confidence=0.84, model="omnipulse-local-agent")
