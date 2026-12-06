#!/usr/bin/env python3
"""Assert MCP Inspector tools/list exposes the complete pinned v0.5 tool contract."""

from __future__ import annotations

import json
import sys
from pathlib import Path

EXPECTED = {
    "make_request", "browser_fetch_once", "browser_open", "open_request_session",
    "close_session", "list_sessions", "browser_save_state", "browser_load_state",
    "browser_fetch", "session_make_request", "browser_screenshot", "browser_extract",
    "browser_actions", "browser_evaluate", "browser_network_requests", "browser_network_request",
}

REMOVED = {"fetch", "stealthy_fetch", "bulk_fetch", "bulk_stealthy_fetch",
           "bulk_get", "open_session", "session_fetch", "screenshot"}


def tool_names(value: object) -> set[str]:
    """Accept one tools/list result, optionally inside an Inspector wrapper."""
    lists: list[list] = []

    def collect(node: object) -> None:
        if isinstance(node, dict):
            if "tools" in node:
                if not isinstance(node["tools"], list):
                    raise AssertionError("MCP tools field must be a list")
                lists.append(node["tools"])
                return
            for nested in node.values():
                collect(nested)
        elif isinstance(node, list):
            for nested in node:
                collect(nested)

    collect(value)
    if len(lists) != 1:
        raise AssertionError(f"Expected one MCP tools list, observed {len(lists)}")
    names: set[str] = set()
    for item in lists[0]:
        if not isinstance(item, dict) or not isinstance(item.get("name"), str) or not item["name"]:
            raise AssertionError("Malformed MCP tool descriptor")
        name = item["name"]
        if name in names:
            raise AssertionError(f"Duplicate MCP tool name: {name}")
        names.add(name)
    return names


def assert_contract(payload: object) -> None:
    names = tool_names(payload)
    missing = EXPECTED - names
    unexpected = names - EXPECTED
    if missing or unexpected:
        raise AssertionError(
            f"Scrapling v0.5 MCP contract failed: missing={sorted(missing)} "
            f"unexpected={sorted(unexpected)} "
            f"removed_tools_still_exposed={sorted(REMOVED & names)}"
        )


def main() -> int:
    if len(sys.argv) != 2:
        raise SystemExit("usage: assert_mcp_inspector_tools.py <inspector-json>")

    raw = Path(sys.argv[1]).read_text(encoding="utf-8")
    try:
        payload = json.loads(raw)
    except json.JSONDecodeError as exc:
        raise AssertionError(f"MCP Inspector did not emit valid JSON: {exc}") from exc

    assert_contract(payload)
    print(f"MCP Inspector tools/list OK: exact set of {len(EXPECTED)} v0.5 tools observed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
