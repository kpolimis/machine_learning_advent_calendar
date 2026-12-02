# Panel Synthesis: machine_learning_advent_calendar

## 1. CONSENSUS (3+ models, high confidence)

| # | Finding | Models | Notes |
|---|---|---|---|
| C1 | **Live Socrata credentials are hardcoded in `notebook.ipynb` and `notebook copy.ipynb`.** This is a Stage 0 failure, and history is already compromised. | 5/5 | Claude, MiMo and Grok also caught a **second, different inline app token** (`AKPv…`). Everyone agrees: rotate first, then purge history, then add gitleaks or detect-secrets. Day 1's `load_dotenv()` pattern proves the right approach was already known. |
| C2 | **There is no importable code layer.** No `src/`, tests, Makefile, `pyproject.toml`, CI or `.env.example`. Ingestion is copy-pasted across notebooks. | 5/5 | The promised `data_loader.py` doesn't exist. The claim that "Friday labs reuse the local pipeline" cannot be true today. |
| C3 | **MLflow in `docker-compose.yml` is misconfigured.** | 5/5 | Three problems: <br>• `MLFLOW_TRACKING_URI=http://0.0.0.0:5000` is set on the server, not on the notebook client, which needs `http://mlflow:5000`. <br>• The `mlflow_data` volume is declared but never used. <br>• The backend store is not explicitly persisted. |
| C4 | **Filenames lie about contents.** | 5/5 | `chicago_taxi_full_test.csv` comes from `limit=1`. `chicago_taxi_200k_test.csv` holds at most 100k rows, and only 10 in the copy notebook. |
| C5 | **`warnings.filterwarnings("ignore")` in Day 1 hides dtype and coercion signals.** | 5/5 | |
| C6 | **The stray `1/0` cell breaks Restart & Run All.** | 5/5 | |
| C7 | **There is no schema, dtype or row-count contract at the Socrata boundary.** | 5/5 | `from_records` produces object dtypes. Null-only fields drop out of pages. Empty results flow through silently. |
| C8 | **The synthetic-model fallback in the API makes `/health` and `/predict` look green with no trained model.** | 4/5 (Claude, GPT, Muse, Grok) | Fix: fail fast unless `ALLOW_SYNTHETIC_MODEL=1`. All four caveat that `server.py` isn't in the pack. |
| C9 | **Curriculum and data contract drift across docs.** | 4/5 (Claude, Muse, Grok, MiMo) | <br>• Wine Quality (`lessons.md`) vs Chicago Taxi (actual notebook). <br>• 20 / 25 / 24+7 days across different docs. |
| C10 | **Output paths depend on the working directory.** | 4/5 | `datasets/...` and `../../datasets/...` coexist. |
| C11 | **No retry or backoff, with 800–1800s timeouts.** | 4/5 (GPT, Muse, Grok, MiMo) | |
| C12 | **The sample is a convenience sample, not representative.** | 4/5 (GPT, Muse, Grok, MiMo) | It covers weeks 30–31 of 2019 only, which brings seasonality and event confounds. No train/test split or temporal holdout exists yet. |
| C13 | **Pagination uses `$limit/$offset` without `$order`.** | 3/5 (Claude, GPT, Grok) | Pages are unstable and can overlap or skip rows. |
| C14 | **Missing pack files make parts of the review provisional.** | 4/5 | Missing: `server.py`, both Dockerfiles, `environment.yml`, `.gitignore`, days 2–24. |

## 2. DIVERGENCE

- **Where MLflow artifacts actually go.**
  - Claude says that with a local-path `--default-artifact-root`, clients write artifacts to *their own* filesystem, so they vanish with the notebook container. MiMo says artifacts disappear because the named volume is unused.
  - **Claude is substantively right, but for a slightly wrong reason.** MLflow 2.x enables `--serve-artifacts` by default. However, an explicit local `--default-artifact-root` still gives experiments a filesystem `artifact_location`, so clients write locally.
  - MiMo is wrong. `./mlruns` is bind-mounted at `/mlflow/artifacts`, so anything the server writes there persists. The real losses are metadata (SQLite or `./mlruns` in the container's working directory) and client-side artifacts.
- **Day 1's live query silently returns about 1000 rows (Socrata's default `$limit`).**
  - Only Grok flagged this. It is plausible and high-impact, since learners would profile one page and believe they have two weeks.
  - Muse notes the cell is truncated mid-query, so this can't be fully confirmed. **Treat it as likely and verify.**
- **The `tempfile.mkdtemp()` path fix.**
  - MiMo recommends `mkdtemp()` for dataset outputs. Muse says that breaks lineage.
  - **Muse is correct.** Use deterministic paths (for example `datasets/raw/...` with a content-hash manifest) and keep `mkdtemp` for tests. This also flags a tension in `ADVENT_2026_PLAN.md` itself.
- **Licensing.**
  - Muse praises the CC BY-NC / MIT dual license as "most professional." Grok and MiMo point out it lives in `notes/README-dev.md`, not a root `LICENSE`, and is ambiguous within mixed notebook files.
  - **Grok and MiMo are right.** The intent is good, but the implementation is not legally effective.
- **Statistical "p-hacking risk."**
  - Muse warns of p-hacking. GPT and Grok note there are no inferential tests, so it cannot be alleged.
  - **GPT and Grok are right.** The valid concern is over-claiming population conclusions from a two-week sample.
- **`VISUAL_STANDARDS.md` scope.**
  - MiMo calls it over-specified and says to defer it. Others say it applies but can't be checked.
  - This is low stakes. Defer enforcement until charts exist.
- **Scratch notebooks: delete or scrub?**
  - The panel leans toward delete (Claude, Muse, MiMo). Either works once keys are rotated and history is rewritten.

## 3. FALSE POSITIVES / Overstatements

- **MiMo: "`chicago_taxi_200k_test.csv` holds one row."** This is wrong. It conflates that file with `chicago_taxi_full_test.csv`, which comes from `limit=1`.
- **MiMo: artifacts are lost because `mlflow_data` is unmounted.** This misreads the bind mount, as explained in Divergence above.
- **MiMo: week 30 of 2019 may be "partial" and return empty.** This is not a real risk for ISO week 30. The general "assert non-empty" guard is still valid.
- **MiMo: Socrata caps `$limit` around 50k.** This is SODA 2.0-era behavior and unverified for this endpoint. Don't rely on it; instead check whether each page is short.
- **MiMo: `tempfile.mkdtemp()` for data outputs.** This is counterproductive advice.
- **Muse: the warnings filter hides "Socrata truncation warnings."** sodapy emits its notices through `logging`, not `warnings`, so the filter doesn't hide them. The dtype and pandas portion of the finding stands.
- **Muse: dual license is "correctly" done.** This is overstated; see Divergence.
- **Muse: p-hacking risk.** No tests exist, so this cannot be alleged.
- **Claude: the speed-feature `inf` is hidden by the warnings filter.** This is minor. Pandas division by zero yields `inf` without a warning anyway. The `inf`/`NaN` risk itself is real.

## 4. PRIORITY STACK (top 3)

1. **Contain the credential leak today.**
   - Rotate all five tokens.
   - Delete or scrub both scratch notebooks and run `git filter-repo`.
   - Add `.env.example`.
   - Fail closed if the token is `None`; Grok notes it otherwise runs unauthenticated without complaint.
   - Add gitleaks and nbstripout to pre-commit.
2. **Extract one deterministic, validated ingestion module and make the notebooks clients of it.** It should include:
   - Explicit `limit`, `order="trip_id"` and short-page termination.
   - Timeouts plus retry.
   - Dtype and schema validation (pandera or Pydantic) and row-count asserts.
   - Raw Parquet plus a manifest (query, rows, sha256, timestamp).
   - Honest filenames and deterministic paths.

   At the same time:
   - Remove `1/0` and the global warnings filter.
   - Add Makefile, `pyproject.toml` and ruff.
   - Add nbmake CI that runs notebooks against a small sample.
3. **Make the compose stack fail loudly instead of silently.**
   - Give MLflow an explicit persisted `--backend-store-uri`.
   - Use server-proxied artifacts (`--artifacts-destination`, or drop the explicit local `--default-artifact-root`).
   - Set the client `MLFLOW_TRACKING_URI=http://mlflow:5000` and remove or use the dead volume.
   - Return 503 when the model is missing, unless `ALLOW_SYNTHETIC_MODEL=1`.
   - Add a test that container recreation preserves runs.

*(Next after these: reconcile `lessons.md`, the README and the 2026 plan into one dataset/day manifest, and document the sampling scope of weeks 30–31.)*

TIEBREAKER: NO