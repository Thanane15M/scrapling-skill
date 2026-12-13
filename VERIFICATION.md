# Verification matrix — Scrapling 0.5

**Scrapling evidence review: 2026-10-21; MCP Inspector security review: 2026-12-13.** PyPI released upstream **0.5**
on 2026-10-17. The existence of CI scripts is *not* evidence that the
current branch passed: check exact workflow run before promoting a status.

| Claim | Status / precise boundary |
| --- | --- |
| Pinned upstream version is 0.5 | VERIFIED from PyPI/tag and UPSTREAM_VERSION |
| Stealthy replaces Dynamic browser classes | VERIFIED upstream migration guide |
| Network history replaces capture_xhr | VERIFIED upstream docs; site-specific capture NOT_PROVEN |
| ContentSpider supports Markdown corpus workflows | VERIFIED upstream docs; real crawl NOT_PROVEN |
| MCP v0.5 exposes 16 named tools, no bulk | VERIFIED upstream docs; Inspector confirmation conditional on green current CI |
| Python imports/parameter assumptions work in pinned wheel | VERIFIED_IN_CI only when quality gate passes |
| MCP stdio initialization/tools/list work | VERIFIED_IN_CI only when MCP black-box passes |
| MCP Inspector 2.19.0 and Node.js 22.24.0 are pinned for security qualification | VERIFIED configuration; runtime compatibility is NOT_PROVEN until CI passes at the exact PR SHA |
| Inspector 2.15.0 and 2.16.0 publicly disclose additional security fixes (fetch guard, event-stream limits, server.json preview, daemon verification, SSE stream bounds) | VERIFIED upstream releases; no production security attestation. Inspector is pinned as CI stdio tool only; non-CLI modes and any deployed MCP service remain NOT_PROVEN. The previously tracked picomatch advisory GHSA-fc5q-39xc-vjpf was withdrawn; upstream issue #3000 was closed on 2026-12-13. This is not a local dependency audit. |
| Inspector 2.17.0 fixes an SSRF guard bypass involving IPv4-embedded IPv6 addresses (GHSA-v2gx-m79c-pvxj) | VERIFIED upstream release; exposure in the local stdio tools/list check and deployed services NOT_PROVEN. |
| Inspector 2.18.0 escapes server-controlled terminal control characters in CLI, mcpdo and TUI (GHSA-2mr9-588x-f57x) | VERIFIED upstream release; exact stdio tools/list compatibility NOT_PROVEN until CI passes; no claim about deployed services or other modes. |
| Inspector 2.19.0 (2026-12-11) adds authorization and content-viewer security fixes | VERIFIED upstream; exposure in stdio and compatibility at the new SHA NOT_PROVEN until tested. |
| Node.js 22.24.0 (2026-12-09) addresses high-severity vulnerabilities in the 22.x line | VERIFIED upstream; exact local exposure and runtime compatibility NOT_PROVEN until tested. |
| response.follow method/body/params inheritance removed | VERIFIED upstream migration guide |
| robots.txt fetch error can block crawl with robots_txt_obey=True | VERIFIED upstream migration guide |
| Adaptive relocation guarantees correct business fields | REJECTED — semantics require validation |
| Cleaned Markdown is safe to execute as agent instructions | REJECTED — content remains untrusted |
| Browser works on every target website | NOT_PROVEN without authorized site/runtime E2E |

## Authoritative references

- https://pypi.org/project/scrapling/0.5/
- https://github.com/D4Vinci/Scrapling/blob/v0.5/docs/migrating-to-v0.5.md
- https://github.com/D4Vinci/Scrapling/blob/v0.5/docs/ai/mcp-server.md
- https://github.com/D4Vinci/Scrapling/blob/v0.5/docs/ai/building-rag-systems.md
- https://github.com/modelcontextprotocol/inspector/releases/tag/2.14.0
- https://github.com/modelcontextprotocol/inspector/releases/tag/2.15.0
- https://github.com/modelcontextprotocol/inspector/releases/tag/2.16.0
- https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0
- https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0
- https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x
- https://github.com/modelcontextprotocol/inspector/releases/tag/2.19.0
- https://github.com/modelcontextprotocol/inspector/issues/3000
- https://nodejs.org/en/blog/release/v22.24.0
- https://nodejs.org/en/blog/vulnerability/december-2026-security-releases

## Verification and release gates

~~~bash
python -m pip install -r requirements-dev.txt
python scripts/validate_markdown.py
python scripts/validate_skill.py
python scripts/verify_upstream.py
~~~

CI also uses pinned MCP Inspector 2.19.0 on Node.js 22.24.0 to inspect 16 tools through stdio. This does
not prove authorized browser startup or target-site extraction.
Before production use, exercise realistic browser, HTTP, robots, DOM drift,
checkpoint, schema-validation and error cases. Recheck compatibility when
upstream version, MCP protocol, Python dependencies or target changes.

VERIFIED = source/observation supports *exact* claim; VERIFIED_IN_CI = passed
for the *exact* commit; PARTIAL = missing material proof; NOT_PROVEN = no
production claim; REJECTED = contradicted or insecure absolute statement.
