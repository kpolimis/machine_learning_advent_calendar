SHELL := /bin/bash
.DEFAULT_GOAL := help

.PHONY: help install install-dev lint fmt check test notebook-check \
        docker-build docker-up docker-down secrets clean

# ── Help ──────────────────────────────────────────────────────────────────────
help: ## Show available targets
	@awk 'BEGIN {FS = ":.*##"; printf "\nUsage:\n  make \033[36m<target>\033[0m\n\nTargets:\n"} \
	  /^[a-zA-Z_-]+:.*?##/ { printf "  \033[36m%-20s\033[0m %s\n", $$1, $$2 }' $(MAKEFILE_LIST)

# ── Install ───────────────────────────────────────────────────────────────────
install: ## Install runtime dependencies
	uv sync

install-dev: ## Install all dependencies including dev extras
	uv sync --extra dev

# ── Lint / Format ─────────────────────────────────────────────────────────────
lint: ## Run ruff check and format check (no auto-fix)
	uv run ruff check .
	uv run ruff format --check .

fmt: ## Auto-fix formatting and import order with ruff
	uv run ruff format .
	uv run ruff check --fix .

# ── Secrets scan ──────────────────────────────────────────────────────────────
secrets: ## Scan for accidentally committed credentials
	@! grep -rInE \
		--exclude-dir=.git --exclude-dir=.venv --exclude-dir=.ruff_cache \
		--exclude-dir=.pytest_cache --exclude-dir=__pycache__ \
		--exclude-dir=ml_advent_calendar.egg-info --exclude=Makefile \
		-e '\bre_[A-Za-z0-9]{8,}' \
		-e '\bsk-[A-Za-z0-9]{8,}' \
		-e '^[A-Z_]+[[:space:]]*=[[:space:]]*["'"'"']?[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}' \
		. \
		|| { echo "Secret scan FAILED: possible credential above"; exit 1; }
	@echo "Secret scan clean."

# ── Tests ─────────────────────────────────────────────────────────────────────
test: ## Run pytest (exits 0 with a notice if no tests exist yet)
	@if [ -d tests ] && [ -n "$$(find tests -name 'test_*.py' -o -name '*_test.py' 2>/dev/null)" ]; then \
		uv run pytest tests/ -v --tb=short; \
	else \
		echo "No tests found — add tests/ to satisfy Stage 1 (REPO_STANDARDS.md)"; \
	fi

# ── Notebooks ─────────────────────────────────────────────────────────────────
notebook-check: ## Validate all .ipynb files are valid JSON with nbformat >= 4
	@uv run python - <<'EOF'
import json, sys
from pathlib import Path
errors = []
notebooks = sorted(Path("notebooks").rglob("*.ipynb"))
if not notebooks:
    print("No notebooks found")
    sys.exit(1)
for nb_path in notebooks:
    try:
        nb = json.loads(nb_path.read_text())
    except json.JSONDecodeError as e:
        errors.append(f"{nb_path}: invalid JSON — {e}")
        continue
    fmt = nb.get("nbformat", 0)
    if fmt < 4:
        errors.append(f"{nb_path}: nbformat {fmt} < 4")
if errors:
    print("NOTEBOOK ERRORS:")
    for e in errors:
        print(f"  {e}")
    sys.exit(1)
print(f"OK — {len(notebooks)} notebooks valid (nbformat >= 4)")
EOF

# ── Docker ────────────────────────────────────────────────────────────────────
docker-build: ## Build the week01-data_foundations image
	docker build -f notebooks/week01-data_foundations/Dockerfile .

docker-up: ## Start all services via docker compose
	docker compose up -d

docker-down: ## Stop all services via docker compose
	docker compose down

# ── Full check (CI parity) ────────────────────────────────────────────────────
check: lint secrets test ## Run lint + secrets scan + tests (matches CI)

# ── Clean ─────────────────────────────────────────────────────────────────────
clean: ## Remove Python and tool caches
	find . -type d -name __pycache__ -not -path './.git/*' -exec rm -rf {} + 2>/dev/null || true
	rm -rf .pytest_cache .ruff_cache
	@echo "Clean."
