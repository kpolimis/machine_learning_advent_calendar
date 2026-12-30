# Changelog

All notable changes to ML Engineer Advent Calendar are documented here.
Format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

---

## [Unreleased]

### Added
- CI `Run tests` step — full pytest suite (71 tests) now gates pushes in the
  smoke-test job (#24)
- CI `api-container` job — builds `Dockerfile.api`, boots the container, and
  polls `/health` until healthy (#24, #26)
- `scripts/api/requirements.txt` — lean API-only dependency subset for
  `Dockerfile.api` (fastapi/uvicorn/sklearn/joblib) (#26)
- `tests/test_week02_utils.py` — `load_taxi()` synthetic fallback + empty-result
  tests with a no-download fixture (#25)
- docker-compose `api` service healthcheck on `/health` (#26)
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
- Week 02 days 5–10 notebooks modernized to the 2026 stack + distill.pub style:
  narrative-first markdown, Key-insight blockquotes, stub+assert exercises;
  all six re-executed clean end-to-end (#21)
- Week 02 days 5–10 Dockerfiles rebuilt on the week01 uv pattern
  (`uv sync --frozen` from repo-root `pyproject.toml`/`uv.lock`) (#21)
- README quickstart now documents `uv sync --extra dev` + Docker; conda
  instructions removed (#20)
- `Dockerfile.api` — installs from `scripts/api/requirements.txt` instead of
  `notes/requirements.txt`; no longer bakes `models/` into the image (the
  startup fallback trains and persists one at `MODEL_PATH`) (#26)
- `scripts/api/server.py` — absolute import `scripts.api.utils`, matching the
  uvicorn module path `scripts.api.server:app` (#26)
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

### Fixed
- `load_taxi()` now logs a warning and raises `RuntimeError` instead of
  silently returning an empty DataFrame when the data download fails (#25)
- Ruff lint errors resolved repo-wide; `ruff check` and `ruff format --check`
  both exit 0 (#19)

### Removed
- Legacy conda `environment.yml` (repo migrated to uv; week01
  `requirements.txt` kept — actively consumed by the week01 Dockerfile) (#20)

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
