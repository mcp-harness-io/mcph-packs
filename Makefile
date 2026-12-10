.DEFAULT_GOAL := help
.PHONY: help setup lint verify test build clean

help: ## Show available targets
	@grep -E '^[a-zA-Z_-]+:.*?## ' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "  %-10s %s\n", $$1, $$2}'

setup: ## Install dependencies
	uv sync

lint: ## Lint with ruff
	uv run ruff check .

verify: ## Verify all packs
	@for pack in packs/*/; do \
		if [ -f "$${pack}mcph-pack.yaml" ]; then \
			echo "Verifying $${pack}..."; \
			uv run mcph pack verify "$${pack}"; \
		fi \
	done

test: lint verify ## Run linter, pack verification, and test suite
	uv run pytest

build: ## Build distribution packages (sdist and wheel)
	uv build

clean: ## Remove build artifacts and caches
	rm -rf .pytest_cache .ruff_cache dist build
	find . -type d -name __pycache__ -not -path "./.venv/*" -prune -exec rm -rf {} +
