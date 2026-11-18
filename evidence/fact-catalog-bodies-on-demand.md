---
name: Memory as a fact catalog with bodies read on demand
kind: technique
attached_to:
  - {to: small-always-loaded-layer, as: technique}
---
Serve memory without embeddings: the agent sees a compact title-and-description fact catalog, finds more with lexical search and reads bodies on demand; short directives are injected whole, and records past a fixed character budget are omitted whole.

## Sources
- sources/repos/open-inspect__background-agents.md: docs/MEMORY.md and packages/shared/src/types/memories.ts (unmeasured)

## History
- 2026-11-18 b146: created from the Open-Inspect repo study
