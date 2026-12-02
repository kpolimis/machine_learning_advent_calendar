# ML Engineer Advent Calendar — 2026 Modernization Plan

## Context for reviewers

This is a 25-day Jupyter notebook series for ML engineering skill development.
The existing 24 notebooks (days 1–24, weeks 1–6) need modernization. A new
Week 7 (days 25–31) on AI Systems Performance Engineering is being added.

## Current state (days 1–24)

| Week | Theme | Days | Status |
|------|-------|------|--------|
| 1 | Data Foundations | 1–4 (messy, multiple versions) | Needs cleanup + restyle |
| 2 | ML Fundamentals | 5–10 | Needs 2026 stack update |
| 3 | Deep Learning & Transformers | 11–15 | Needs HuggingFace 2026 update |
| 4 | Software Engineering for ML | 16–19 | Needs uv/ruff modernization |
| 5 | MLOps & Deployments | 20–22 | Needs MLflow 2.x + modern CI |
| 6 | Responsible ML | 23–24 | Needs calibration + fairness updates |

## Stack modernization targets

- **Replace**: conda `environment.yml` → `uv` + `pyproject.toml` + `ruff`
- **Replace**: raw pandas imports at top → narrative-first distill.pub style cells
- **Replace**: SageMaker-centric AWS examples → provider-agnostic where possible
- **Add**: `tempfile.mkdtemp()` for idempotent workspace management

## Notebook style target (distill.pub)

Every notebook must follow this pattern:
- Narrative-first: markdown explaining WHY before every code cell
- Key insights in blockquotes: `> **Key insight:** ...`
- Short cells (≤15 lines of logic)
- ASCII diagrams for architecture/data flow
- Learning arc: build a mental model, not just run commands
- Under 25 cells unless topic genuinely requires more

## New Week 7 — AI Systems Performance Engineering (days 25–31)

Drawing from Fregly (2026) *AI Systems Performance Engineering* (O'Reilly):

| Day | Topic | Key skills | Fregly ref |
|-----|-------|------------|------------|
| 25 | GPU Architecture Mental Model | Threads/warps/blocks, shared memory, Roofline | Ch. 2, 6 |
| 26 | Profiling Before Optimizing | PyTorch Profiler, NVTX markers, bottleneck ID | Ch. 7, 8, 13 |
| 27 | torch.compile deep dive | TorchDynamo, TorchInductor, graph breaks | Ch. 14 |
| 28 | Mixed Precision + Tensor Cores | BF16/FP8, AMP, real throughput measurement | Ch. 9 |
| 29 | Writing a Triton Kernel | Tiled GEMM, autotuning launch params | Ch. 14 |
| 30 | Speculative Decoding | Draft-verify paradigm, TTFT/TPOT tradeoffs | Ch. 15 |
| 31 | MoE at Scale: Amazon Ergo + Trainium3 | MoE routing, sparse activation, SRAM decode, Bedrock | Ch. 15, 17–19 |

Day 31 capstone synthesizes the full week: custom silicon + MoE architecture +
disaggregated decode, grounded in Amazon Ergo (1.1T params, 55B active, 2,200 tok/s
on Trainium3SR). Mixtral 8x7B as runnable stand-in with documented Ergo swap points.

## Review questions for the panel

1. Which existing notebooks (days 1–24) have the most outdated content / highest
   modernization ROI?
2. Are the Week 7 day assignments in the right order for a learning arc? What's missing?
3. For each day, what's the single most important runnable demonstration that would
   make this real (not just a walkthrough)?
4. What would an ML engineer interviewing at Databricks, Anthropic, Lambda, or
   AWS think of this calendar — gaps, strengths, what's overdone?
5. Which 3 days would you cut if forced to pick the lowest-value content?
