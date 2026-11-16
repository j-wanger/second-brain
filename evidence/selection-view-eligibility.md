---
name: Let the selector see only one eligible, same-protocol evaluation
kind: technique
attached_to:
  - {to: record-harness-version, as: technique}
---
A selector sees only one named, selection-eligible, non-test evaluation whose rows share one protocol hash. Exclude a candidate that is invalid, unevaluated, partly evaluated or missing a score, with a written reason; never impute.

## Sources
- notes/items/gh-proteus-evolve-proteus.md: Proteus's SelectionView in proteus/core/search.py; unmeasured
- notes/items/gh-simple-agent-lab-rsihub.md: RSIHub's gate compares child to parent only when both were scored on the same task_set_hash, else rejects

## History
- 2026-11-16 b23: created from Proteus
- 2026-11-16 b23: Sources line from RSIHub; statement unchanged
