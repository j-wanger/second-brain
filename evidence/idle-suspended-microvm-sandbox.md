---
name: Per-conversation microVM sandboxes suspend when idle
kind: technique
attached_to:
  - {to: provision-sandbox-on-demand, as: technique}
  - {to: isolation-layer-matches-threat, as: technique}
---
Run each conversation's sandbox as a microVM suspended after 60 idle seconds and terminated 4 hours after suspension; name the local container provider dangerous and refuse it outside development.

## Sources
- sources/repos/langfuse__langfuse.md: lambdaMicrovm.ts and sandbox/config.ts, the dangerous-docker provider (unmeasured)

## History
- 2026-11-18 b138: created from the langfuse repo study
- 2026-11-19 b168: attached to isolation-layer-matches-threat as technique (promotion pass): microVMs in production, the container provider refused outside development
