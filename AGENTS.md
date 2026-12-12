# AGENTS.md

Rules for AI agents working in this repository (`mcp-harness-labs/mcph-packs`).

## Repository Purpose

This repository holds official and community-contributed Harness Packs for MCP Harness (`mcph`). Each pack is a self-contained subdirectory under `packs/<name>/`.

## Workflow & PR Rules

1. Each pack must have:
   - `mcph-pack.yaml` validating with `mcph pack verify`.
   - Comprehensive unit tests in `packs/<name>/tests/`.
2. Always create a branch that includes the issue number in its name (e.g., `feat/<issue-number>-<short-description>`).
3. Always run `uv run mcph pack verify packs/<name>` and `uv run pytest` before proposing changes.
4. Use Conventional Commits (`feat:`, `fix:`, `docs:`, `test:`, `chore:`).
5. Open a Pull Request referencing the issue (e.g., `Closes #<issue-number>`) and wait for user approval before merging.
