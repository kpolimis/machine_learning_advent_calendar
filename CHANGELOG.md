# Changelog

All notable changes to ML Engineer Advent Calendar are documented here.
Format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

---

## [Unreleased]

### Added
- `src/config.py` — Pydantic `Settings` class for all env-configurable knobs
  (Socrata credentials, model path, log level/format, datasets dir) (#10)
- `src/logging_config.py` — `configure_logging()` with LOG_LEVEL / LOG_FORMAT
  env vars and idempotent repeated-call behaviour (#12)
- `tests/` — 48-test pytest suite at 100% src/ coverage (#6, #9)
  - `test_ingestion.py` — _get_page, fetch_chicago_taxi, TAXI_SCHEMA
  - `test_logging_config.py` — configure_logging, _resolve_level, _resolve_fmt
  - `test_config.py` — Settings defaults, env var overrides, frozen mutability
- `scripts/api/utils.py` — renamed from `utisl.py`; `load_or_create_model()`
  now returns `RandomForestClassifier`, uses `logging` instead of `print` (#13)
- CI `notebook-dry-run` job — papermill parse + AST syntax check on days 1–2
  without kernel startup or network calls (#5)
- Branch protection on `main` — all four CI status checks required (#4, #8)
- `pydantic-settings>=2.6` as a project dependency

### Changed
- Ruff rule set expanded to `B, S, T20, SIM, C90`; per-file-ignores configured
  for notebooks, notes/, tests/, scripts/ (#7)
- `server.py` — `PredictResponse` model, full return-type annotations (#13)
- `week01/utils.py` — PEP 484 type annotations on all five public functions;
  `requests.get` gains `timeout=30` (#11)
- Panel synthesis `.md` files moved from repo root to `notes/` (#14)
- `src/data/ingestion.py` — `pandera` → `pandera.pandas` (removes FutureWarning)
- Notebook bugs fixed: split `sentences` list in day_15, invalid f-string
  backslash escapes in day_24, `zip(..., strict=False)` in day_14/day_15/day_25,
  unused loop var `step → _` in day_30 (#7)
- `pyproject.toml` — `[tool.pytest.ini_options]` section; `pytest-cov>=5.0` dev dep

---

## [2026.0] — 2026-11-30

### Added
- Week 7 (Days 25–31): AI Systems Performance Engineering notebooks
- Full distill.pub notebook style pass
- `Dockerfile.base`, `Dockerfile.api`, `docker-compose.yml`
- GitHub Actions CI: lint, notebook validity, import smoke test, Docker build
- `Makefile` with `help`, `lint`, `fmt`, `test`, `notebook-check`, `docker`, `clean`
- `src/data/ingestion.py` — Chicago taxi Socrata ingestion with retry + Pandera validation
- Week 1–6 notebooks: data foundations, ML fundamentals, deep learning,
  software engineering, MLOps, responsible ML
- `scripts/api/server.py` — FastAPI serving endpoint with `/health`, `/predict`, `/sample`
