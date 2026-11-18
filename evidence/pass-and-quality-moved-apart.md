---
name: Pass rate and code quality moved in opposite directions
kind: finding
attached_to:
  - {to: passing-code-still-erodes, as: evidence+}
  - {to: no-weighted-composite-score, as: evidence+}
---
One model at xhigh effort had fewer strict passes but cleaner code (77.75% of lines flagged) than at medium (94.25%), which left 216,881 lines including 41,265 lines of scratch files.

## Sources
- notes/items/gh-humanlayer-advanced-context-engineering-for-coding-agents-blob-main-benchmark.md: SlopCodeBench post, single runs; the rule-based scanner may miss newer models' slop patterns

## History
- 2026-11-16 b14: created from the SlopCodeBench post
- 2026-11-17 b131: Sources line from the advanced-context-engineering repo study
- 2026-11-18 f-b131: humanlayer__advanced-context-engineering-for-coding-agents line removed (verifier b131, log 18150): same post of the same repository cited twice for one finding
