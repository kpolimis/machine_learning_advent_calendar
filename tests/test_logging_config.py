"""Tests for src/logging_config.py."""

from __future__ import annotations

import io
import logging

import pytest

from src.logging_config import _resolve_fmt, _resolve_level, configure_logging


class TestResolveLevel:
    def test_string_info(self):
        assert _resolve_level("INFO") == logging.INFO

    def test_string_debug(self):
        assert _resolve_level("debug") == logging.DEBUG

    def test_integer_passthrough(self):
        assert _resolve_level(logging.WARNING) == logging.WARNING

    def test_none_defaults_to_info(self, monkeypatch):
        monkeypatch.delenv("LOG_LEVEL", raising=False)
        assert _resolve_level(None) == logging.INFO

    def test_none_reads_env_var(self, monkeypatch):
        monkeypatch.setenv("LOG_LEVEL", "DEBUG")
        assert _resolve_level(None) == logging.DEBUG

    def test_invalid_string_raises(self):
        with pytest.raises(ValueError, match="Unknown log level"):
            _resolve_level("BOGUS")


class TestResolveFmt:
    def test_explicit_fmt_returned_unchanged(self):
        fmt = "%(message)s"
        assert _resolve_fmt(fmt) == fmt

    def test_default_text_format(self, monkeypatch):
        monkeypatch.delenv("LOG_FORMAT", raising=False)
        result = _resolve_fmt(None)
        assert "%(asctime)s" in result
        assert "%(levelname)" in result

    def test_json_format(self, monkeypatch):
        monkeypatch.setenv("LOG_FORMAT", "json")
        result = _resolve_fmt(None)
        assert '"level"' in result
        assert '"msg"' in result

    def test_unknown_format_env_falls_back_to_text(self, monkeypatch):
        monkeypatch.setenv("LOG_FORMAT", "yaml")
        result = _resolve_fmt(None)
        assert "%(asctime)s" in result


class TestConfigureLogging:
    def _root_stream_handlers(self) -> list[logging.StreamHandler]:
        return [h for h in logging.getLogger().handlers if isinstance(h, logging.StreamHandler)]

    def teardown_method(self):
        root = logging.getLogger()
        root.handlers = [h for h in root.handlers if not isinstance(h, logging.StreamHandler)]
        root.setLevel(logging.WARNING)

    def test_adds_handler(self):
        configure_logging(level="INFO")
        assert len(self._root_stream_handlers()) >= 1

    def test_no_duplicate_handlers_on_repeated_calls(self):
        configure_logging(level="INFO")
        configure_logging(level="INFO")
        assert len(self._root_stream_handlers()) == 1

    def test_level_is_set(self):
        configure_logging(level="DEBUG")
        assert logging.getLogger().level == logging.DEBUG

    def test_custom_stream(self):
        buf = io.StringIO()
        configure_logging(level="INFO", stream=buf)
        logging.getLogger("test.logging_config").info("hello from test")
        output = buf.getvalue()
        assert "hello from test" in output

    def test_env_level_respected(self, monkeypatch):
        monkeypatch.setenv("LOG_LEVEL", "ERROR")
        configure_logging()
        assert logging.getLogger().level == logging.ERROR

    def test_invalid_level_raises(self):
        with pytest.raises(ValueError, match="Unknown log level"):
            configure_logging(level="NOTLEVEL")

    def test_json_format_produces_json_like_output(self, monkeypatch):
        monkeypatch.setenv("LOG_FORMAT", "json")
        buf = io.StringIO()
        configure_logging(level="INFO", stream=buf)
        logging.getLogger("test.json").info("structured")
        output = buf.getvalue()
        assert '"level"' in output
