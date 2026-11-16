---
name: Separate network policy per phase
aliases: [inference-host allowlist]
kind: technique
attached_to:
  - {to: lethal-trifecta, as: technique}
---
Give the agent phase and the grading phase separate network policies. The agent's allowlist adds only the exact model inference host, so the outbound channel is closed while it works.

## Sources
- notes/items/gh-harbor-framework-harbor.md: Harbor's network policy, enforced in Docker by an egress-control sidecar

## History
- 2026-11-16 b8: created from Harbor
