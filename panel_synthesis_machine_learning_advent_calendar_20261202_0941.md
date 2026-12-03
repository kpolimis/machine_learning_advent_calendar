# Panel Synthesis: ML Advent Calendar Repository

## 1. CONSENSUS (3+ models, high confidence)

| # | Finding | Models | Notes |
|---|---|---|---|
| **C1** | **`src/data/ingestion.py` is orphaned.** No notebook imports `fetch_chicago_taxi`. Day 1, `notebook.ipynb` and `notebook copy.ipynb` each run their own Socrata pull with different limits and timeouts. | 5/5 | Central finding. The prior panel's fixes landed in a layer nobody runs. The "Friday labs reuse local ETL" claim is false. |
| **C2** | **The scratch notebooks write files whose names misdescribe their contents.** `chicago_taxi_full_test.csv` comes from `limit=1`. `chicago_taxi_200k_test.csv` holds at most 100k rows (only 10 in the copy notebook). | 5/5 | Prior-panel C4 is unfixed where learners actually run code. |
| **C3** | **No tests, CI, Makefile, `.env.example`, Settings class or exception hierarchy.** `ruff`/`pytest` are declared but nothing enforces them. | 5/5 | Stage 0/1 is unproven. |
| **C4** | **The dependency contract is broken.** | 4–5/5 | Details below. |
| **C5** | **Notebook paging has no `$order`.** Pages can overlap or skip rows silently. Only the unused library orders by `trip_id`. | GPT, Muse, Grok, MiMo | |
| **C6** | **Output paths depend on the working directory.** Day 1 writes to `../../datasets/...`; scratch notebooks write to `datasets/...`. Results differ by launch location and inside the container. | 5/5 | |
| **C7** | **The curriculum has no single source of truth.** | Claude, Muse, Grok, MiMo | Details below. |
| **C8** | **`notes/docker.md` still documents the broken MLflow config** that `docker-compose.yml` fixed. It acts as a second, incompatible deployment spec. | GPT, Muse, Grok, MiMo | |
| **C9** | **The documented synthetic-model fallback** in `notes/server.md` would give a green `/health` with no trained model. | GPT, Muse, Grok, MiMo | Conditional: `server.py` is not in the pack. |
| **C10** | **The sample is a convenience window** (ISO weeks 30–31 of 2019, summer). It is presented as a "200k-row sample" with no disclosure of the sampling frame and no temporal holdout reserved. | GPT, Muse, Grok, MiMo | |
| **C11** | **No row-count or non-empty assertion.** A 0-row fetch passes Pandera and gets a valid-looking manifest. | Grok, MiMo, GPT (partial) | |
| **C12** | **`TAXI_SCHEMA` doesn't cover every column the notebooks use** (centroids, tolls, extras, community areas). With `strict=False`, drift in those columns goes undetected. | GPT, Grok, MiMo | |
| **C13** | **Socrata tokens are in git history** (per prior panel, 5/5). | Muse, Grok, MiMo; GPT asks for an audit | Treat as live until a history audit proves otherwise. |
| **Keep** | **Praised as correct and worth keeping:** the `ingestion.py` design (`$order`, bounded retry, Pandera at the boundary, sha256 sidecar) and the compose MLflow healthcheck / `service_healthy` / client URI fix. | 4–5/5 | Don't simplify either back into notebook cells. |

**C4 details (dependency contract):**
- **Missing direct imports:** `sodapy`, `python-dotenv` and `requests` are not declared (Claude, GPT, Grok).
- **Platform-hostile core deps:** `triton` and `bitsandbytes` sit in core dependencies and break macOS/CPU installs (Claude, GPT, Muse, MiMo, Grok).
- **No lockfile** (Claude, GPT, Grok).
- **README drift:** the README says conda/`environment.yml` while `pyproject.toml` assumes uv (Claude, GPT, Grok, MiMo).

**C7 details (curriculum drift):**
- README: 25 days.
- Intro cells: 20 days.
- Plan: 24 + 7 = 31 days.
- `lessons.md` still says Week 1 is UCI Wine Quality, but the notebooks use Chicago Taxi.

## 2. DIVERGENCE

**D1. Is `src` importable, and is wiring a "10-line diff"?**
- **Muse and MiMo:** just add `from src.data.ingestion import …` to Day 1.
- **Claude and Grok:** that import fails as things stand. The reasons:
  - There is no `[build-system]` or package config, so nothing is installed.
  - Notebooks run from `notebooks/week01-…/`, not the repo root.
  - Compose doesn't mount `./src`.
  - The top-level package name `src` is an anti-pattern (MiMo concurs on the naming).
- **Verdict: Claude and Grok are correct.** Packaging (`src/ml_advent/`, hatchling, `pip install -e .` in the Dockerfile, `./src` mount) must come before or alongside the notebook rewrite. Otherwise the "fix" fails in the container.

**D2. Does `_get_page` retry on 4xx?**
- **Claude:** `raise_for_status()` raises `HTTPError`, a subclass of `RequestException`. So 400/401/403 are caught and retried for about 62 s, then surface as a generic "retries exhausted."
- **GPT and Grok:** the function is truncated, so retry-exhaustion behavior can't be verified.
- **Verdict: likely correct but needs a 2-minute check.** It is the common bug for a `try: … raise_for_status() … except RequestException` shape. Either way, the fix is cheap and should come with a test:
  - classify 4xx (except 429) as fatal;
  - honor `Retry-After`;
  - don't sleep after the final attempt.

**D3. Output naming.**
- **Muse and Grok:** `{weeks}w-{run_date}` naming is honest. Keep it.
- **MiMo:** embed a verified row count in the name.
- **Claude:** run-date naming means Day 2 can't deterministically find Day 1's output, and same-day reruns overwrite.
- **Verdict:** the names are honest, but **Claude's chaining point is the real issue.** Encode the request window (not the run date) or add a manifest/`latest` pointer. Then actually verify the sha256 the manifest records. Row count belongs in the manifest, not the filename.

**D4. MLflow compose correctness.**
- **GPT, Muse and Grok:** the topology is fixed.
- **GPT raises a real residual issue:** the server image is `mlflow:2.6.0` while the client requires ≥2.17. Client/server version skew is a legitimate risk; align them.
- **Grok:** the `api` service lacks `depends_on: mlflow` (minor, valid).
- **MiMo's S2:** says `mlflow_data` is unused in the live compose. See False Positives.

**D5. The seaborn `FutureWarning` filter.**
- **Grok:** a narrowly scoped filter with a comment that dtype warnings must stay visible. Keep it.
- **Muse and MiMo:** it hides coercion or forward-compat signals.
- **Verdict: Grok is right.** It is scoped to `module="seaborn"` and `FutureWarning` only, and does not suppress pandas dtype warnings.

**D6. Secrets.**
- **Muse, Grok and MiMo:** confirmed via the prior panel.
- **GPT:** unproven from current excerpts.
- **Resolution:** this is not a real conflict. Rotate the tokens (cheap, irreversible exposure is assumed), run `gitleaks` on history, and add a pre-commit hook.

## 3. FALSE POSITIVES / Likely Wrong

1. **MiMo S2, "`mlflow_data` volume declared but unused."** This describes the stale `notes/docker.md`, not the live `docker-compose.yml`. MiMo's own silent-failure section and three other models confirm the sqlite backend sits on that named volume. The real action is to delete the stale doc, not patch compose.
2. **Grok, "artifacts may die because 2.6.0 lacks `--serve-artifacts`."** Artifact serving has been enabled by default since MLflow 2.0. This is low risk; the version skew (D4) is the real MLflow concern.
3. **MiMo, "`payment_type`/`company` missing `coerce=True`."** If coercion is set at the `DataFrameSchema` level, it applies to all columns. These are string columns receiving JSON strings anyway. This is not a defect.
4. **MiMo, ISO-week claims.**
   - It says `date_extract_woy` is ISO week-of-year "not the same as Python's `isocalendar().week`." ISO week *is* what `isocalendar()` returns, so the statement contradicts itself.
   - It also misplaces Lollapalooza. Lolla 2019 (Aug 1–4) falls in ISO week **31**, not 30.
   - The underlying point (event confounding) stands; the specifics are wrong.
5. **MiMo W3, hardcoded module constants such as `DOMAIN` and `DATASET_ID` violate the Settings rule.** This over-applies a rule meant for training hyperparameters, secrets and paths. Stable endpoint constants are fine. Token, page size and output dir *should* move to Settings.
6. **Muse, "wiring is a 10-line diff that instantly fixes C2/C11/C13."** Directionally right but understated, because of D1.
7. **Minor speculation.** These are not wrong, but they are not actionable now:
   - MiMo: "User will run out of content at day 20."
   - MiMo: `trip_id` insert-shift during paging. The dataset is historical (2013–2023), so this is a negligible risk.

## 4. PRIORITY STACK

**Precondition (not counted, ~15 minutes):** rotate the Socrata tokens, run `gitleaks` on history, and add a pre-commit secret scan. This is a Stage 0 fail and costs almost nothing.

1. **Make one real data path.**
   - Package as `src/ml_advent/`: add `[build-system]`, `pip install -e .` in the Dockerfile, and mount `./src` in compose.
   - Rewrite Day 1 to call `fetch_chicago_taxi` with repo-root-anchored paths from a Settings object.
   - Delete `notebook.ipynb` and `notebook copy.ipynb`.
   - Extend `TAXI_SCHEMA` to every column the notebooks use, and assert `len(df) > 0`.
   - Disclose the sampling frame (two summer weeks of 2019) in Day 1.
   - **Fixes:** C1, C2, C5, C6, C11, C12.
2. **Fix the environment contract.**
   - Declare the missing direct deps; drop `sodapy` if the library replaces it.
   - Split dependency groups: core / dl / perf (with `sys_platform == 'linux'` markers on triton and bitsandbytes) / dev.
   - Commit `uv.lock`.
   - Align the MLflow server and client versions.
   - Make the README and Dockerfiles use this same contract.
   - Delete or banner-stamp `notes/docker.md`.
   - **Fixes:** C4, C8, D4. Without this, Day 1 doesn't install on a Mac.
3. **Install an executable quality gate.**
   - `Makefile` targets plus CI running `ruff`, `pytest`, `nbstripout --verify`, and clean-kernel execution of published notebooks against a small fixture (papermill or nbval).
   - Ingestion tests:
     - 503→200 recovers;
     - 400 does **not** retry (and fix that if D2 is confirmed);
     - a short page terminates paging;
     - an empty fetch raises;
     - a duplicate `trip_id` fails the schema.
   - **Fixes:** C3 and D2, and prevents regressions of everything above.

The deferred item after this stack is curriculum drift (C7). Settle on one calendar doc and gate `server.py` synthetic models behind `ALLOW_SYNTHETIC_MODEL=1`.

TIEBREAKER: NO