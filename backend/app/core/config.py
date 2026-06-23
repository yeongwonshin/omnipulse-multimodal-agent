from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_env: str = "local"
    app_name: str = "OmniPulse Multimodal Agent"
    api_host: str = "0.0.0.0"
    api_port: int = 8080
    cors_origins: str = "http://localhost:5173"

    llm_provider: str = "mock"
    asr_provider: str = "mock"
    vision_provider: str = "mock"
    vector_provider: str = "memory"

    database_url: str = "sqlite:///./omnipulse.db"
    redis_url: str = "redis://localhost:6379/0"
    s3_endpoint: str = "http://localhost:9000"
    s3_access_key: str = "omnipulse"
    s3_secret_key: str = "omnipulse-secret"
    s3_bucket: str = "omnipulse-cases"

    jwt_secret: str = "change-me"
    pii_masking_enabled: bool = True
    audit_log_enabled: bool = True
    max_upload_mb: int = 250
    human_review_threshold: float = 0.72
    critical_alert_threshold: float = 0.90

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    @property
    def cors_origin_list(self) -> list[str]:
        return [origin.strip() for origin in self.cors_origins.split(",") if origin.strip()]


@lru_cache
def get_settings() -> Settings:
    return Settings()
