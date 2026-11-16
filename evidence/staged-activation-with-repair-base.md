---
name: Activate a self-edited harness only after a gate, from a frozen snapshot
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
---
A self-editing harness runs from its last accepted snapshot, read-only; edits go to a separate candidate, gated by a model-free viability check before evaluators. On failure the harness rolls back, keeping the candidate as the repair base.

## Sources
- notes/items/gh-proteus-evolve-proteus.md: docs/EPISODE.md sections 2-4 and native_activation.py; a source-tree hash proves which tree booted; unmeasured

## History
- 2026-11-16 b23: created from Proteus
