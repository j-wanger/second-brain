---
name: "Record a canonical hash of the tool surface each run sees"
kind: technique
attached_to:
  - {to: record-harness-version, as: technique}
---
Record a sha256 of the whole tool surface each run exposes, every tool's name, description and full input schema as sorted canonical JSON, so two runs can be checked to have seen the same context.

## Sources
- notes/items/gh-snyk-agent-scan.md: the note's proposal from ServerSignature capture; passes only if a run manifest exists and the tool list can be dumped
- notes/items/invariantlabs-ai-blog-mcp-security-notification.md: the note's proposal: hash every context element, tool descriptions included, into the run manifest and refuse to score a cell differing from the baseline except in the element under test (untested)

## History
- 2026-11-16 b69: created from Snyk Agent Scan
- 2026-11-17 b69: attached Invariant Labs' MCP post
