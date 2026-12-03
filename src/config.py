"""Project-wide configuration loaded from environment variables.

Usage::

    from src.config import settings

    token = settings.socrata_app_token
    path  = settings.model_path

``Settings`` is a *frozen* Pydantic v2 ``BaseSettings`` instance — values are
read once at import time and are immutable.  Override them in tests with::

    import os
    os.environ["LOG_LEVEL"] = "DEBUG"
    # re-import or call Settings() directly for a fresh instance
"""

from __future__ import annotations

from pathlib import Path

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """All environment-configurable knobs for the ML Advent Calendar project."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        frozen=True,
        extra="ignore",
    )

    # ── Socrata data ingestion ────────────────────────────────────────────────
    socrata_app_token: str = Field(default="", alias="SOCRATA_APP_TOKEN")
    socrata_api_key: str = Field(default="", alias="SOCRATA_API_KEY")
    socrata_api_secret: str = Field(default="", alias="SOCRATA_API_SECRET")

    # ── Model serving ─────────────────────────────────────────────────────────
    model_path: Path = Field(
        default=Path("/app/models/model.joblib"),
        alias="MODEL_PATH",
    )

    # ── Logging ───────────────────────────────────────────────────────────────
    log_level: str = Field(default="INFO", alias="LOG_LEVEL")
    log_format: str = Field(default="text", alias="LOG_FORMAT")

    # ── Dataset paths ─────────────────────────────────────────────────────────
    datasets_dir: Path = Field(
        default=Path("datasets/raw"),
        alias="DATASETS_DIR",
    )


settings = Settings()
