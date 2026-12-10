from pathlib import Path

import pytest
from mcph.config import StdioServerConfig
from mcph.extensions import LoadedPack, load_pack, resolve_pack
from mcph.mcp_client import ServerSnapshot, ToolInfo
from mcph.rules import RuleContext

TIMEOUT = 5.0
CORE_PACK_DIR = Path(__file__).parent.parent


@pytest.fixture(autouse=True)
def isolated_state_dir(tmp_path, monkeypatch):
    """Keep every test away from the real state directory, where OAuth tokens live."""
    state = tmp_path / "mcph-state"
    monkeypatch.setenv("MCPH_STATE_DIR", str(state))
    return state


@pytest.fixture(scope="session")
def core_pack() -> LoadedPack:
    """The core pack loaded directly from this repo directory."""
    return load_pack(resolve_pack(str(CORE_PACK_DIR), Path.cwd()))


@pytest.fixture(scope="session")
def core_rules(core_pack):
    """The rules of the core pack by id."""
    return {rule.id: rule for rule in core_pack.rules}


@pytest.fixture
def snapshot_with():
    """Make the snapshot of a server that has tools with the given names."""

    def make(*tool_names: str) -> ServerSnapshot:
        return ServerSnapshot(
            server_name="demo",
            server_version="1.0.0",
            protocol_version="2024-11-05",
            startup_seconds=0.1,
            tools=tuple(ToolInfo(name=name, description="A tool.") for name in tool_names),
        )

    return make


@pytest.fixture
def context_with():
    """Make the context of a rule run for a stdio server with tools of the given names."""

    def make(*tool_names: str) -> RuleContext:
        snapshot = ServerSnapshot(
            server_name="demo",
            server_version="1.0.0",
            protocol_version="2024-11-05",
            startup_seconds=0.1,
            tools=tuple(ToolInfo(name=name, description="A tool.") for name in tool_names),
        )
        return RuleContext(
            server=StdioServerConfig(name="demo", transport="stdio", command="demo"),
            timeout=TIMEOUT,
            snapshot=snapshot,
        )

    return make
