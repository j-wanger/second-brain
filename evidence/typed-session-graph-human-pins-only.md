---
name: Compile each turn into a typed memory graph without a model, pinning only the human's words
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
  - {to: write-provenance-gate, as: technique}
---
Each turn, extract typed nodes (constraint, decision, artifact, progress) and typed edges from tool calls and user corrections with code, no model call. Only messages the human wrote can become pinned constraints; injected runtime context and job notices cannot.

## Sources
- sources/repos/icyaaaww__dsh-soul.md: src/skeleton.js; five edge kinds (derived, supersedes, depends, supports, contradicts) stored in local SQLite (unmeasured)

## History
- 2026-11-17 b132: created from the dsh-soul repository
