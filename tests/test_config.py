"""Tests for src/config.py."""

from __future__ import annotations

from pathlib import Path

import pytest

from src.config import Settings


class TestSettingsDefaults:
    """Verify defaults when no env vars or .env are present."""

    def _fresh(self, monkeypatch) -> Settings:
        """Return a Settings instance with all relevant env vars cleared."""
        for var in [
            "SOCRATA_APP_TOKEN",
            "SOCRATA_API_KEY",
            "SOCRATA_API_SECRET",
            "MODEL_PATH",
            "LOG_LEVEL",
            "LOG_FORMAT",
            "DATASETS_DIR",
        ]:
            monkeypatch.delenv(var, raising=False)
        return Settings(_env_file=None)

    def test_socrata_token_defaults_empty(self, monkeypatch):
        s = self._fresh(monkeypatch)
        assert s.socrata_app_token == ""

    def test_socrata_key_defaults_empty(self, monkeypatch):
        s = self._fresh(monkeypatch)
        assert s.socrata_api_key == ""

    def test_model_path_default(self, monkeypatch):
        s = self._fresh(monkeypatch)
        assert s.model_path == Path("/app/models/model.joblib")

    def test_log_level_default_info(self, monkeypatch):
        s = self._fresh(monkeypatch)
        assert s.log_level == "INFO"

    def test_log_format_default_text(self, monkeypatch):
        s = self._fresh(monkeypatch)
        assert s.log_format == "text"

    def test_datasets_dir_default(self, monkeypatch):
        s = self._fresh(monkeypatch)
        assert s.datasets_dir == Path("datasets/raw")


class TestSettingsFromEnv:
    """Verify env vars are picked up correctly."""

    def test_model_path_from_env(self, monkeypatch):
        monkeypatch.setenv("MODEL_PATH", "/custom/model.pkl")
        s = Settings(_env_file=None)
        assert s.model_path == Path("/custom/model.pkl")

    def test_log_level_from_env(self, monkeypatch):
        monkeypatch.setenv("LOG_LEVEL", "DEBUG")
        s = Settings(_env_file=None)
        assert s.log_level == "DEBUG"

    def test_log_format_json_from_env(self, monkeypatch):
        monkeypatch.setenv("LOG_FORMAT", "json")
        s = Settings(_env_file=None)
        assert s.log_format == "json"

    def test_datasets_dir_from_env(self, monkeypatch):
        monkeypatch.setenv("DATASETS_DIR", "/data/lake")
        s = Settings(_env_file=None)
        assert s.datasets_dir == Path("/data/lake")

    def test_case_insensitive(self, monkeypatch):
        monkeypatch.setenv("log_level", "WARNING")
        s = Settings(_env_file=None)
        assert s.log_level == "WARNING"


class TestSettingsFrozen:
    def test_frozen_raises_on_mutation(self, monkeypatch):
        monkeypatch.delenv("LOG_LEVEL", raising=False)
        s = Settings(_env_file=None)
        with pytest.raises((TypeError, AttributeError, ValueError)):
            s.log_level = "DEBUG"  # type: ignore[misc]
