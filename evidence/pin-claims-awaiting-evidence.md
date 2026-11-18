---
name: "Claims awaiting evidence are pinned when carried state is cut"
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
When state carried between review steps is full, cut established items, oldest first. Claims awaiting evidence are pinned and never cut, since a cut claim cannot name the evidence it needs; if they cannot fit, stop with a named error.

## Sources
- sources/repos/saphan-ai__proven.md: Proven internal/markov/state.go and ADR-0048 in docs/ARCHITECTURE.md; unmeasured

## History
- 2026-11-18 b154: created from the Proven repo study
