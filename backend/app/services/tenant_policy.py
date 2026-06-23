from dataclasses import dataclass, field


@dataclass
class TenantPolicy:
    tenant_id: str
    allowed_modalities: set[str] = field(default_factory=lambda: {"text", "audio", "video", "image", "document"})
    external_model_allowed: bool = True
    require_review_for_high_risk: bool = True
    data_retention_days: int = 365


class TenantPolicyService:
    def get_policy(self, tenant_id: str) -> TenantPolicy:
        if tenant_id.startswith("regulated-"):
            return TenantPolicy(
                tenant_id=tenant_id,
                external_model_allowed=False,
                require_review_for_high_risk=True,
                data_retention_days=90,
            )
        return TenantPolicy(tenant_id=tenant_id)
