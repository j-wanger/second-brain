---
name: "Record a canonical hash of the tool surface each run sees"
kind: technique
attached_to:
  - {to: record-harness-version, as: technique}
---
Record a sha256 of the whole tool surface each run exposes, every tool's name, description and full input schema as sorted canonical JSON, so two runs can be checked to have seen the same context.

## Sources
- notes/items/gh-snyk-agent-scan.md: the note's proposal from ServerSignature capture, for comparability between runs, not security; passes only if a run manifest exists and the tool list can be dumped

## History
- 2026-11-16 b69: created from Snyk Agent Scan
- 2026-11-17 b69: attached Invariant Labs' MCP post
- 2026-11-17 f-b69: Snyk Sources line carries 'for comparability, not security' (verifier b69, log 10679), moved from a duplicate line on record-harness-version; statement unchanged
- 2026-11-17 f-b69: Invariant Sources line removed (verifier b69, log 10760): it was the note's harness plan and duplicates the applies line; statement unchanged
