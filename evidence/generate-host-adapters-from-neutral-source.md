---
name: "Generate per-host agent adapters from one host-neutral source"
kind: technique
attached_to:
  - {to: derived-knowledge-checkable-against-origin, as: technique}
---
Author skills and reviewer agents once in a host-neutral tree; generate each host's copy marked as generated, and have CI run a check mode that rejects drift between source and copies.

## Sources
- sources/repos/fallow-rs__fallow.md: scripts/generate-agent-adapters.mjs and docs/development/ai-tooling.md (unmeasured)

## History
- 2026-11-17 b125: created from the fallow repo study
