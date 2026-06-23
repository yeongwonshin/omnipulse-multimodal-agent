from dataclasses import dataclass


@dataclass
class ModelRoute:
    provider: str
    model: str
    reason: str
    estimated_cost_weight: float


class CostAwareModelRouter:
    """Select model route by modality and risk.

    Production deployments can connect this to a real cost table and SLA policy.
    """

    def route(self, modality: str, risk_hint: str = "LOW") -> ModelRoute:
        if risk_hint in {"HIGH", "CRITICAL"}:
            return ModelRoute(
                provider="premium-vlm-llm",
                model="high-accuracy-multimodal",
                reason="고위험 케이스이므로 정확도 우선 provider를 선택합니다.",
                estimated_cost_weight=1.0,
            )
        if modality in {"audio", "text"}:
            return ModelRoute(
                provider="standard-llm-asr",
                model="cost-efficient-agent",
                reason="일반 케이스는 비용 효율 provider를 우선 사용합니다.",
                estimated_cost_weight=0.35,
            )
        return ModelRoute(
            provider="balanced-vlm",
            model="balanced-multimodal",
            reason="시각 입력은 균형형 VLM 경로로 분석합니다.",
            estimated_cost_weight=0.65,
        )
