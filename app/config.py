"""Configuration for the RandaVerify Self-Hosted portal API.

This server is a thin proxy in front of RandaVerify's hosted backend
(api.randaverify.com). It exposes a local /api/* surface to the
customer's frontend, holds per-request Bearer tokens, and forwards
calls upstream. No NIN, no wallet, no users are stored locally.
"""
from pydantic_settings import BaseSettings
from typing import List


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    # ---- Upstream: api.randaverify.com -------------------------------------
    # All NIN verifications, login, wallet, and transactions go here. Your
    # per-customer credentials authenticate against this base URL.
    randaverify_api_base_url: str = "https://api.randaverify.com/v1"

    # Default reason for /api/nin/verify when the caller doesn't supply one.
    # See https://docs.randaverify.com/v1/ops/reasons/ for the canonical list.
    default_verification_reason: str = "corporate"

    # ---- Local server ------------------------------------------------------
    api_host: str = "0.0.0.0"
    api_port: int = 8000
    debug: bool = False

    # ---- CORS --------------------------------------------------------------
    # Frontends allowed to call this server. Add your portal's public URL.
    allowed_origins: str = "http://localhost:3000,http://localhost:5174,http://127.0.0.1:3000,http://127.0.0.1:5174"

    @property
    def cors_origins(self) -> List[str]:
        return [origin.strip() for origin in self.allowed_origins.split(",")]

    class Config:
        env_file = ".env"
        case_sensitive = False


settings = Settings()
