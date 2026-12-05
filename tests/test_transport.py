"""Verify the transport arguments main() passes to FastMCP.run()."""

from typing import Any

import pytest

from mcp_airflow_api import mcp_main


@pytest.mark.parametrize(
    ("argv", "env_type", "expected"),
    [
        (
            ["--type", "streamable-http", "--auth-disable"],
            None,
            {
                "transport": "streamable-http",
                "host": "127.0.0.1",
                "port": 8000,
                "stateless_http": True,
            },
        ),
        (
            ["--auth-disable"],
            "streamable-http",
            {
                "transport": "streamable-http",
                "host": "127.0.0.1",
                "port": 8000,
                "stateless_http": True,
            },
        ),
        (["--type", "stdio", "--auth-disable"], None, {"transport": "stdio"}),
    ],
)
def test_main_run_arguments(
    monkeypatch: pytest.MonkeyPatch,
    argv: list[str],
    env_type: str | None,
    expected: dict[str, Any],
) -> None:
    """Streamable HTTP runs stateless; stdio gets no HTTP options."""
    for name in ("FASTMCP_TYPE", "FASTMCP_HOST", "FASTMCP_PORT"):
        monkeypatch.delenv(name, raising=False)
    if env_type:
        monkeypatch.setenv("FASTMCP_TYPE", env_type)
    calls: list[dict[str, Any]] = []
    monkeypatch.setattr(mcp_main.mcp, "run", lambda **kw: calls.append(kw))
    monkeypatch.setattr(mcp_main.mcp, "auth", None)

    mcp_main.main(argv)

    assert calls == [expected]
