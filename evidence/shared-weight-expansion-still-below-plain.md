---
name: "Down-weighting model query expansions helped but stayed below plain hybrid"
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
Giving model query-expansion variants one shared weight budget instead of a full vote each raised a 40-question dev slice from 24 to 34 correct as the budget shrank, below plain hybrid's 36; on 430 held-out questions it trailed by 43.

## Sources
- sources/repos/garrytan__gbrain.md: docs/eval-bench.md; one recorded draw of the non-deterministic variants replayed in every cell; the knob ships off

## History
- 2026-11-23 b177: created from gbrain note item 35 (measurement lens)
