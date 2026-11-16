---
name: Enforce no-network by OS principal, not by environment
kind: technique
attached_to:
  - {to: fixed-boundary-over-approvals, as: technique}
---
Run sandboxed commands as a dedicated OS user whose traffic firewall rules block. Proxy variables and stub binaries first on PATH only advise: any process that opens its own socket escapes them.

## Sources
- notes/items/openai-com-index-building-codex-windows-sandbox.md: the Codex Windows prototype's advisory block, replaced by an offline local user keyed in firewall rules; read through a machine-written summary checked against code

## History
- 2026-11-16 b25: created from the Codex Windows sandbox post
