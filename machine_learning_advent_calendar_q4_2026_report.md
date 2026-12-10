---
title: "machine_learning_advent_calendar — Q4 2026 Progress Report"
author: "kpolimis"
date: "2026-12-05"
geometry: margin=1in
fontsize: 11pt
colorlinks: true
---

# machine_learning_advent_calendar — Q4 2026 Progress Report

**Period:** 2026-10-01 -- 2026-12-31  
**Current phase:** See roadmap  
**Report date:** 2026-12-05

---

## Work Shipped

### Merged Pull Requests

| # | Title | Merged | AI-assist | Time |
|---|---|---|---|---|
| #3 | feat(week01): complete data foundations week — days 3–4, Dockerfile, utils, clou | 2026-12-03 | — | ~(0 (git) |

**Total:** 1 PRs · 94 files touched · Avg lead time: N/A

_Line delta (context only, not a quality signal): +18212 / -0 across 94 files._

### AI-Assistance Attribution

| Category | PR count |
|---|---|
| Agent-authored (LLM wrote, human reviewed) | 0 |
| Agent-assisted (LLM pair, human drove) | 0 |
| Manual | 0 |

_Tag PRs with `ai:agent`, `ai:assisted`, or `ai:manual` labels for auto-population._

### Commit Activity

| Metric | This quarter | Prev quarter | Δ |
|---|---|---|---|
| Total commits (excl. merges) | 19 | 0 | +19 |
| Milestone-advancing weeks | 1 | 0 | +1 |
| Deployments to prod | 0 (no GitHub releases) | 0 (no GitHub releases) | — |
| Change-failure rate | 0% (0/1 PRs) | — | — |
| Rework signals (reverts + hotfix PRs) | 0 | — | — |
| External review this quarter? | _Fill in: PRs reviewed by non-author / adversarial LLM review sessions_ | — | — |

### Phases / Milestones Completed

_Fill in manually: list phase names completed this quarter._

---

## Issues & Tickets

_Formal tickets are a subset of work — see PRs above for the full picture._

| Metric | Count |
|---|---|
| Issues opened this quarter | 17 |
| Issues closed this quarter | 17 |
| Net delta (closed − opened) | 0 |

**Closed issues:**

| # | Title | Closed |
|---|---|---|
| #18 | refactor(p2): add src/data/transforms.py — separate schema coercion from ingesti | 2026-12-03 |
| #17 | chore(p2): update week01 Dockerfile to use uv sync --frozen instead of pip | 2026-12-03 |
| #16 | chore(p2): add nbstripout to pre-commit — strip notebook cell outputs before com | 2026-12-03 |
| #15 | docs(p2): add CHANGELOG.md | 2026-12-03 |
| #14 | chore(p1): move panel synthesis .md files from repo root to notes/ | 2026-12-03 |
| #13 | fix(p1): rename scripts/api/utisl.py → utils.py and add type hints + docstrings | 2026-12-03 |
| #12 | feat(p1): add src/logging_config.py with configure_logging() | 2026-12-03 |
| #11 | fix(p1): add type hints to week01/utils.py public functions | 2026-12-03 |
| #10 | feat(p1): add src/config.py Pydantic Settings class | 2026-12-03 |
| #9 | test(p1): add pytest suite for src/ — Stage 1 ≥60% coverage | 2026-12-03 |
| #8 | ops(p0): enable branch protection on main — require CI status checks | 2026-12-03 |
| #7 | fix(p0): expand ruff rule set — add B, S, T20, SIM, C90 | 2026-12-03 |
| #6 | test: add pytest suite for src/data/ingestion.py | 2026-12-03 |
| #5 | ci: add papermill dry-run check for days 1–2 notebooks | 2026-12-03 |
| #4 | ops: enable branch protection on main — require CI status checks | 2026-12-03 |
| #2 | Commit credential notebooks after Socrata rotation (day1_ingestion_profiling, we | 2026-12-03 |
| #1 | Socrata token rotation: rotate exposed app token before committing credential no | 2026-12-03 |

**Resolution breakdown:**

| Resolution | Count |
|---|---|
| Fixed / shipped | 17 |
| Won't fix / descoped | 0 |
| Duplicate / stale | 0 |

### Ticket Hygiene

| Metric | Count |
|---|---|
| Merged PRs with a backing issue | 0 |
| Merged PRs with no backing issue | 1 |
| Coverage rate | 0% |
| Issues created before PR first commit | _not auto-checked_ |
| Known-but-unticketed problems | _Fill in: known issues not yet ticketed_ |

**PRs without a backing issue (untracked work):**

| #3 | feat(week01): complete data foundations week — days 3–4, Dockerfile, utils, clou | 2026-12-03 |

_Target: 80%+ of PRs backed by an issue before work starts. Issue timing target: created ≥24h before first commit on the backing branch._

---

## What Didn't Ship

_Auto-seeded from last quarter's Q-target labels. Classification required: Scoping failure / Execution failure / Prioritization change._

| # | Title | Classification | Root cause (1 sentence) | Next quarter? |
|---|---|---|---|---|
_none_


_No slippage — all Q-target items shipped._


---

## Prior-Quarter Accountability

_Last quarter's EOQ Statement, graded here. Locked — cannot be reworded._

**Prior EOQ Statement:**
> _Carry forward from last quarter's report — fill in manually._

**Verdict:** `[ ] Delivered  [ ] Partial  [ ] Missed`  
**What changed from the original commitment:**  
_Fill in at EOQ._

**Commitment hit rate (last 4 quarters):** _Fill in: N/M delivered over trailing 4 quarters_

---

## Q4 Commitment

_Issues committed to this quarter, auto-populated from `Q4-target` label. LLM-adjusted estimates: S=0.5h, M=2h, L=6h._

| # | Title | Size | LLM-adj hrs | Definition of Done | Shipped? | Actual hrs | Est ratio |
|---|---|---|---|---|---|---|---|
_none_

**Triage summary:** 0 Q4-target · 0 backlog · 0 gated  
**LLM-adjusted Q4 hours:** 0.0h

**Estimation calibration (trailing 4Q):** _Fill in at EOQ: median actual/estimate ratio over trailing 4Q_  
_Fill Est ratio column at EOQ. Recalibrate S/M/L constants when median ratio drifts >1.5×._

---

## Q4 Pre-mortem _(fill at planning time)_

_Write 2–3 risks before the quarter starts. Revisit at EOQ — mark each Materialized / Avoided / Wrong._

| Risk | Likelihood (H/M/L) | Mitigation | EOQ outcome |
|---|---|---|---|
_Fill in at planning time: 2–3 risks with likelihood and mitigation._

**Pre-mortem calibration:** _Fill at EOQ — H-risks that materialized vs predicted. Running tally: _Fill in at EOQ__

---

## Architecture Quality

Scored against the gap checklist from
`~/repos/architecture-book/analyses/systems-architecture-practitioners-synthesis.md`
and the 7-book rubric.

| Gap check | Status | Quarters open | Evidence |
|---|---|---|---|
| Circuit breaker on external API calls (Release It!) | closed | — | _link commit/test/ADR_ |
| Idempotency / write-ahead log on state-mutating ops (DDIA) | closed | — | _link commit/test/ADR_ |
| Fitness function / automated quality regression gate (Fund. SA) | closed | — | _link commit/test/ADR_ |
| Silent failure alerting — zero-write runs produce an alert (Release It!) | closed | — | _link commit/test/ADR_ |
| Formal ADRs for non-obvious architectural decisions (Fund. SA 2nd ed) | closed | — | _link commit/test/ADR_ |
| Structured logging / named loggers / no f-string log calls | closed | — | _link commit/test/ADR_ |
| Schema validation / data contracts at layer boundaries (DDIA) | closed | — | _link commit/test/ADR_ |
| Metrics exposed — Prometheus endpoint or Grafana dashboard (DDIA ch.1) | closed | — | _link commit/test/ADR_ |
| Request/job traceability — correlation ID or trace ID in logs (Release It!) | closed | — | _link commit/test/ADR_ |

**Adversarial reviews this quarter:** 0 run · _Fill in_ findings raised · _Fill in_ fixed · _Fill in_ accepted-as-risk  
_(Local frugal multi-LLM orchestration — cross-family panel per `frugal-multi-llm-orchestration-standards.md`)_

**Test coverage:** 100% (from .coverage)  
**Test coverage delta vs prior quarter:** _Fill in: +/- vs last quarter_  
**Coverage denominator:** statement _(statement / branch / new-code only)_  
**Bugs shipped in covered code this quarter:** _Fill in at EOQ._

### ADR Register _(this quarter)_

_ADRs are auto-detected from `docs/adr/*.md` files modified this quarter._

| ADR | Title | Date |
|---|---|---|
_none — no docs/adr/ directory_

---

## Research Validity _(data science / academic repos only)_

_Skip if repo has no analysis, model, or empirical claim._

| Check | Status |
|---|---|
| Hypotheses pre-registered before analysis | _N/A or fill in_ |
| Null / negative results recorded (not file-drawered) | _N/A or fill in_ |
| Train/test or causal split verified — no leakage | _N/A or fill in_ |
| Reported numbers stable across re-runs (seed/env pinned) | _N/A or fill in_ |
| Any previously-reported result changed or retracted this quarter? | _N/A or fill in_ |

**Negative results this quarter:**  
_Fill in: what approaches were tried and ruled out, and why. A quarter of valid negative results is a good quarter._

---

## Reproducibility

_Auto-checked by `eoq_review.py --report <this-file> --repo kpolimis/machine_learning_advent_calendar` at EOQ._

| Check | Type | Expected | Status |
|---|---|---|---|
| Lockfile / dep spec present | file | ~/machine_learning_advent_calendar/uv.lock | [ ] |
| No :latest container tags | grep-absent | ~/machine_learning_advent_calendar/docker-compose.yml:::latest | [ ] |
| Data provenance documented | file | ~/machine_learning_advent_calendar/docs/data/README.md | [ ] |
| CI config present | file | ~/machine_learning_advent_calendar/.github/workflows | [ ] |

---

## Dependency Health

_Run at EOQ. Red items block the next release._

| Check | Result |
|---|---|
| Known CVEs (`pip-audit` / `npm audit`) | pip-audit not installed |
| Outdated direct deps | 28 |
| Dep spec is pinned (not open ranges) | unknown |

---

## Security Posture

| Check | Status |
|---|---|
| Secrets scan clean (`gitleaks` / `trufflehog`) | _not run this quarter_ |
| Branch protection on main (require PR, no force-push) | _not checked_ |
| No hardcoded credentials in codebase | _not checked_ |
| Oldest unpatched CVE age | _not checked_ |

---

## Next Quarter Critical Path

_Fill in: one sentence on what must ship next quarter._

**Gated (blocked on):**

_Fill in: list anything blocked and on what._

---

## Technical Highlights

_What was hard, what was interesting, what changed the architecture._

_Fill in: what was hard, interesting, or changed the architecture._

---

## EOQ Statement

_Format: "By end of [QUARTER], [REPO] ships [specific thing] ([issue #N closed], [artifact Y exists])."_
_Avoid prose that can't be checked. Every claim should map to a row in the checklist below._

> _Fill in: "By end of [QUARTER], [REPO] ships [X] ([issue #N closed], [artifact Y exists])."_

**Externally-checkable artifact:** _Fill in: signed tag / live URL / published hash_  
_Examples: signed git tag, live endpoint URL, published hash, repro command on clean checkout. "Issue closed" is not sufficient._

**Behavioral proof:** _Fill in at EOQ: demo link, test run on fresh clone, or user report confirming the feature works._

### EOQ Verification Checklist

_Run `eoq_review.py --report <this-file> --repo kpolimis/machine_learning_advent_calendar` at quarter close to auto-check these._

| Check | Type | Expected | Status |
|---|---|---|---|
| CI passing on main | ci | last run green | [ ] |
| Test coverage ≥ baseline | coverage | ≥ prior quarter | [ ] |

---

## Self-Assessment _(fill at EOQ)_

**Overall verdict (locked to prior EOQ Statement above):** `[ ] Delivered  [ ] Partial  [ ] Missed`  
_Delivered = externally-checkable artifact exists AND behavioral proof provided. Partial/Missed = default until proven._

1. **EOQ statement delivered?** _(achieved / partial / missed — what specifically changed from the commitment)_  
   _Fill in at EOQ._

2. **What was the hardest part?**  
   _Fill in at EOQ._

3. **What slipped, and was it a scoping / execution / prioritization failure?**  
   _Fill in at EOQ._

4. **What surprised you?** _(good or bad)_  
   _Fill in at EOQ._

5. **Features shipped last quarter: still used / removed / net maintenance burden?**  
   _Fill in at EOQ._

6. **Opportunity cost: top thing deferred to do this work — was the tradeoff right?**  
   _Fill in at EOQ._

7. **Q+1 critical path in one sentence (becomes next quarter's graded commitment):**  
   _Fill in at EOQ._

**Delivery score (1–5):** _Fill in at EOQ. Rate delivery against commitment, not mood._  
**Mood score (1–5, separate):** _Fill in at EOQ. How did the quarter feel? Tracked separately from delivery._

---

_Generated by `standards-playbook/scripts/generate_quarterly_report.py`_  
_Architecture rubric: `~/repos/architecture-book/analyses/`_  
_Standards: `~/repos/standards-playbook/frugal-multi-llm-orchestration-standards.md`_
