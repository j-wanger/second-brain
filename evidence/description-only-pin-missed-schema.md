---
name: "A tool pin that hashed only the description missed schema changes"
status: dropped
kind: finding
attached_to:
  - {to: bind-check-to-hash, as: evidence+}
---
An MCP scanner's pin hashed only each tool's description, not its input schema, so a changed parameter, new parameter or renamed tool under the same key went unflagged; its allow-list matched any approved hash, not that key's.

## Sources
- notes/items/gh-snyk-agent-scan.md: read from code, mcp-scan Storage.py at v0.3.20; the mechanism was removed upstream by v0.4.14

## History
- 2026-11-16 b69: created from Snyk Agent Scan
- 2026-11-17 f-b69: dropped (verifier b69, log 10675): nothing was observed going unflagged; an unmeasured defect read in code is an Implementations line, now on bind-check-to-hash
