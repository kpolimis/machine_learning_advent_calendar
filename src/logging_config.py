"""Centralised logging configuration for the ML Advent Calendar project.

Call ``configure_logging()`` once at the entry-point of scripts, notebooks,
or the FastAPI startup handler.  Subsequent ``logging.getLogger(__name__)``
calls anywhere in the codebase automatically inherit the root-level settings.

Environment variables
---------------------
``LOG_LEVEL``
    One of ``DEBUG``, ``INFO``, ``WARNING``, ``ERROR``, ``CRITICAL``.
    Defaults to ``INFO``.
``LOG_FORMAT``
    ``"json"`` for structured JSON output (useful in containers / cloud runs),
    or ``"text"`` (default) for human-readable console output.
"""

from __future__ import annotations

import logging
import logging.config
import os
import sys

_DEFAULT_FMT = "%(asctime)s %(levelname)-8s %(name)s — %(message)s"
_DATE_FMT = "%Y-%m-%dT%H:%M:%SZ"


def configure_logging(
    level: str | int | None = None,
    fmt: str | None = None,
    stream: object = sys.stderr,
) -> None:
    """Configure the root logger for the project.

    Safe to call multiple times — repeated calls update the root handler in
    place rather than adding duplicate handlers.

    Args:
        level: Log level string (``"DEBUG"``, ``"INFO"``, …) or integer
            constant (e.g. ``logging.DEBUG``).  Falls back to the ``LOG_LEVEL``
            env var, then ``"INFO"``.
        fmt: Log format string passed to ``logging.Formatter``.
            Falls back to ``LOG_FORMAT`` env var (``"json"`` → structured;
            anything else → ``_DEFAULT_FMT``).
        stream: Output stream for the ``StreamHandler``.  Defaults to
            ``sys.stderr`` so that log lines don't corrupt captured stdout.
    """
    resolved_level = _resolve_level(level)
    resolved_fmt = _resolve_fmt(fmt)

    root = logging.getLogger()
    root.setLevel(resolved_level)

    # Remove existing StreamHandlers added by previous configure_logging calls
    # so we don't accumulate duplicates on repeated calls.
    root.handlers = [h for h in root.handlers if not isinstance(h, logging.StreamHandler)]

    handler = logging.StreamHandler(stream)
    handler.setLevel(resolved_level)
    handler.setFormatter(logging.Formatter(resolved_fmt, datefmt=_DATE_FMT))
    root.addHandler(handler)


def _resolve_level(level: str | int | None) -> int:
    if level is None:
        level = os.environ.get("LOG_LEVEL", "INFO")
    if isinstance(level, str):
        numeric = logging.getLevelName(level.upper())
        if not isinstance(numeric, int):
            raise ValueError(f"Unknown log level: {level!r}")
        return numeric
    return level


def _resolve_fmt(fmt: str | None) -> str:
    if fmt is not None:
        return fmt
    env_fmt = os.environ.get("LOG_FORMAT", "text").lower()
    if env_fmt == "json":
        return (
            '{"time": "%(asctime)s", "level": "%(levelname)s",'
            ' "logger": "%(name)s", "msg": %(message)r}'
        )
    return _DEFAULT_FMT
