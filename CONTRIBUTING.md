# Contributing to MCP Harness Packs

Thank you for contributing to `mcph-packs`! This repository holds official and community packs for [MCP Harness (`mcph`)](https://github.com/mcp-harness-labs/mcph).

For general information on authoring packs and rules, see the [MCP Harness Pack Authoring Guide](https://mcp-harness-labs.github.io/mcph/latest/extending/authoring/) and [Official Documentation](https://mcp-harness-labs.github.io/mcph/latest/).

---

## Pack Structure

Every pack lives in its own subdirectory under `packs/<name>/` and must contain a manifest:

```text
packs/<name>/
├── mcph-pack.yaml          # Manifest: name, version, rules, rubrics
├── rules/                  # Python files defining @doctor_rule functions
│   └── my_rule.py
├── rubrics/                # Rubrics for mcph eval (YAML)
│   └── session.yaml
└── tests/                  # Pytest unit tests for the pack
    ├── conftest.py
    └── test_my_pack.py
```

### 1. `mcph-pack.yaml`

The manifest names the pack and lists the files it exports:

```yaml
name: my-pack
version: "1.0.0"
description: Rules and rubrics for checking my domain servers.
rules:
  - rules/my_rule.py
rubrics:
  - rubrics/session.yaml
```

- `name`: Lowercase letters, digits, `_` and `-`.
- `version`: Semantic version string.
- `rules`: Relative paths to `.py` rule files.
- `rubrics`: Relative paths to `.yaml` or `.yml` rubric files.

### 2. Writing Rules

A rule inspects what a server exposes through `RuleContext` and returns findings:

```python
from collections.abc import Iterator
from mcph.extensions import doctor_rule
from mcph.rules import RuleContext, Severity, Issue

@doctor_rule(
    id="my-pack.require_tool_description",
    description="Every tool must have a non-empty description.",
    severity="warn",
)
def require_tool_description(context: RuleContext) -> Iterator[str]:
    assert context.snapshot is not None
    for tool in context.snapshot.tools:
        if not tool.description or not tool.description.strip():
            yield f"tool {tool.name!r} has no description"
```

### 3. Writing Rubrics

A rubric defines binary weighted evaluation criteria in YAML:

```yaml
description: Check that tool inputs are valid and tasks complete successfully.
threshold: 0.8
criteria:
  - id: valid_arguments
    weight: 2
    prompt: Did the agent call tools with valid arguments matching schema?
    needs: [prompt, calls]
  - id: task_completed
    weight: 5
    prompt: Did the agent accomplish the requested user objective?
    needs: [prompt, answer]
```

---

## Local Development & Testing

1. **Install dependencies:**
   ```console
   uv sync
   ```

2. **Verify pack manifests:**
   ```console
   uv run mcph pack verify packs/<name>
   ```

3. **Run unit tests:**
   ```console
   uv run pytest
   ```

4. **Lint code:**
   ```console
   uv run ruff check .
   ```

---

## Submitting a Pull Request

1. Fork the repository and create a branch.
2. Add your pack under `packs/<name>/`.
3. Ensure `mcph pack verify packs/<name>` and `uv run pytest` pass cleanly.
4. Update the catalog table in `README.md`.
5. Submit a pull request.
