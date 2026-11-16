---
name: "Call a model only when a deterministic search stalls, with backoff"
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Run the deterministic search and call a model only after a stall, such as 25 iterations or 30 seconds without coverage gain. Double the stall limit after each call, and cap stall-triggered calls separately.

## Sources
- notes/items/gh-se2p-pynguin.md: Pynguin llmosalgorithm.py _StallTracker; configuration.py defaults

## History
- 2026-11-16 b28: created, from Pynguin
