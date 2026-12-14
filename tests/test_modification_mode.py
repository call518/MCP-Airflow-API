"""Verify state-changing tool registration and dispatch through MCP."""

from unittest.mock import AsyncMock, Mock

import pytest
from fastmcp import Client
from fastmcp.exceptions import ToolError

from mcp_airflow_api.mcp_main import create_mcp_server
from mcp_airflow_api.tools import common_tools


MODIFY_CALLS = {
    "trigger_dag": ({"dag_id": "demo"}, "POST", "/dags/demo/dagRuns"),
    "pause_dag": ({"dag_id": "demo"}, "PATCH", "/dags/demo"),
    "unpause_dag": ({"dag_id": "demo"}, "PATCH", "/dags/demo"),
    "create_connection": (
        {"connection_data": {"connection_id": "demo", "conn_type": "http"}},
        "POST",
        "/connections",
    ),
    "update_connection": (
        {"connection_id": "demo", "connection_data": {"host": "example.org"}},
        "PATCH",
        "/connections/demo",
    ),
    "delete_connection": ({"connection_id": "demo"}, "DELETE", "/connections/demo"),
}


@pytest.fixture
def anyio_backend() -> str:
    """Use the server's asyncio backend."""
    return "asyncio"


@pytest.mark.anyio
@pytest.mark.parametrize(("version", "read_only_count"), [("v1", 47), ("v2", 49)])
@pytest.mark.parametrize(
    ("setting", "allow_modify"),
    [
        (None, False),
        ("false", False),
        ("", False),
        ("typo", False),
        ("1", False),
        ("yes", False),
        ("on", False),
        ("true", True),
        (" TRUE ", True),
    ],
)
async def test_modification_mode(
    monkeypatch: pytest.MonkeyPatch,
    version: str,
    read_only_count: int,
    setting: str | None,
    allow_modify: bool,
) -> None:
    """Only explicit opt-in exposes the six tools and allows requests to Airflow."""
    monkeypatch.setenv("AIRFLOW_API_VERSION", version)
    if setting is None:
        monkeypatch.delenv("ALLOW_MODIFY_OPERATIONS", raising=False)
    else:
        monkeypatch.setenv("ALLOW_MODIFY_OPERATIONS", setting)

    server = create_mcp_server()
    response = Mock()
    response.json.return_value = {}
    request = AsyncMock(return_value=response)
    monkeypatch.setattr(common_tools, "airflow_request", request)

    async with Client(server) as client:
        names = {tool.name for tool in await client.list_tools()}
        assert "list_dags" in names
        if allow_modify:
            assert len(names) == read_only_count + len(MODIFY_CALLS)
            assert MODIFY_CALLS.keys() <= names
            for name, (arguments, method, path) in MODIFY_CALLS.items():
                await client.call_tool(name, arguments)
                assert request.call_args.args == (method, path)
            assert request.await_count == len(MODIFY_CALLS)
        else:
            assert len(names) == read_only_count
            assert names.isdisjoint(MODIFY_CALLS)
            for name, (arguments, _, _) in MODIFY_CALLS.items():
                with pytest.raises(ToolError, match=name):
                    await client.call_tool(name, arguments)
            request.assert_not_awaited()
