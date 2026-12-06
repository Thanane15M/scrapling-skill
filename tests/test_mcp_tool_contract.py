#!/usr/bin/env python3
"""Offline regression fixtures for the pinned MCP tool contract."""
import unittest

from scripts.assert_mcp_inspector_tools import EXPECTED, assert_contract


def payload(names):
    return {"tools": [{"name": name} for name in names]}


class ToolContractTests(unittest.TestCase):
    def test_exact_and_wrapped(self):
        assert_contract(payload(sorted(EXPECTED)))
        assert_contract({"result": payload(sorted(EXPECTED))})

    def test_missing_tool(self):
        with self.assertRaisesRegex(AssertionError, "missing="):
            assert_contract(payload(sorted(EXPECTED)[1:]))

    def test_unknown_extra_tool(self):
        with self.assertRaisesRegex(AssertionError, "unexpected="):
            assert_contract(payload(sorted(EXPECTED) + ["browser_observe"]))

    def test_legacy_extra_tool(self):
        with self.assertRaisesRegex(AssertionError, "removed_tools_still_exposed"):
            assert_contract(payload(sorted(EXPECTED) + ["bulk_fetch"]))

    def test_duplicate_tool(self):
        names = sorted(EXPECTED)
        with self.assertRaisesRegex(AssertionError, "Duplicate"):
            assert_contract(payload(names + names[:1]))

    def test_malformed_and_ambiguous_lists(self):
        for value in ({"tools": {}}, {}, {"tools": [{"name": 1}]},
                      [payload(sorted(EXPECTED)), payload(sorted(EXPECTED))]):
            with self.subTest(value=value), self.assertRaises(AssertionError):
                assert_contract(value)


if __name__ == "__main__":
    unittest.main()
