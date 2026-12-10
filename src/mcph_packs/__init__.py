"""MCP Harness Packs (mcph-packs).

Standard rules and rubrics for MCP Harness (mcph).
"""

from __future__ import annotations

import importlib.metadata
import importlib.resources
from pathlib import Path
from typing import Any

__all__ = [
    "PACKS_DIR",
    "PackPath",
    "get_pack_path",
    "list_packs",
]


class PackPath(Path):
    """A Path to a pack directory that is also callable returning itself."""

    def __call__(self) -> PackPath:
        return self


def _find_packs_dir() -> Path:
    """Locate the packs directory in installed package or local workspace."""
    # 1. Check if packaged inside mcph_packs/packs (installed wheel or package data)
    try:
        ref = importlib.resources.files("mcph_packs").joinpath("packs")
        candidate = Path(str(ref))
        if candidate.is_dir() and any(
            (p / "mcph-pack.yaml").is_file() for p in candidate.iterdir() if p.is_dir()
        ):
            return candidate
    except Exception:
        pass

    # 2. Check relative to this module in source tree (repo_root/packs)
    source_packs = Path(__file__).resolve().parent.parent.parent / "packs"
    if source_packs.is_dir():
        return source_packs

    # 3. Check current working directory ./packs
    cwd_packs = Path.cwd() / "packs"
    if cwd_packs.is_dir():
        return cwd_packs

    # Fallback to importlib.resources ref as Path
    return Path(str(importlib.resources.files("mcph_packs").joinpath("packs")))


def get_pack_path(name: str) -> PackPath:
    """Return the filesystem Path to a pack directory by name.

    Raises FileNotFoundError if the pack is not found or has no mcph-pack.yaml.
    """
    packs_dir = _find_packs_dir()
    pack_dir = packs_dir / name
    manifest = pack_dir / "mcph-pack.yaml"
    if not pack_dir.is_dir() or not manifest.is_file():
        available = ", ".join(list_packs()) or "none"
        raise FileNotFoundError(
            f"Pack {name!r} not found at {pack_dir} (available packs: {available})"
        )
    return PackPath(pack_dir)


def list_packs() -> list[str]:
    """Return the names of all available packs."""
    packs_dir = _find_packs_dir()
    if not packs_dir.is_dir():
        return []
    return sorted(
        p.name
        for p in packs_dir.iterdir()
        if p.is_dir() and (p / "mcph-pack.yaml").is_file()
    )


PACKS_DIR: PackPath = PackPath(_find_packs_dir())


def __getattr__(name: str) -> Any:
    """Allow direct attribute access to packs (e.g. `mcph_packs.core`)."""
    if not name.startswith("_") and name in list_packs():
        return get_pack_path(name)
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")


def __dir__() -> list[str]:
    return sorted(set(list(globals().keys()) + list_packs()))
