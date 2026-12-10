# AGENTS.md

Rules for AI agents working in this repository (`mcp-harness-io/mcph-packs`).

## Repository Purpose

This repository holds official and community-contributed Harness Packs for MCP Harness (`mcph`). Each pack is a self-contained subdirectory under `packs/<name>/`.

## Workflow & PR Rules

1. Each pack must have:
   - `mcph-pack.yaml` validating with `mcph pack verify`.
   - Comprehensive unit tests in `packs/<name>/tests/`.
2. Always run `uv run mcph pack verify packs/<name>` and `uv run pytest` before proposing changes.
3. Use Conventional Commits (`feat:`, `fix:`, `docs:`, `test:`, `chore:`).
