---
name: "Trimming low-scoring retrieved blocks saved evidence tokens but broke one answer"
kind: finding
attached_to:
  - {to: reduce-bulky-input-before-the-model-reads-it, as: mixed}
---
Trimming low-scoring retrieved blocks behind a protected top 3 was non-inferior on three reader models and cut delivered evidence by 36.6% on affected questions, but broke one knowledge-update question whose earlier value sat in a trimmed block.

## Sources
- sources/repos/garrytan__gbrain.md: docs/eval-bench.md; LongMemEval-S; kept as a candidate, not shipped; full report external

## History
- 2026-11-23 b177: created from gbrain note item 33 (measurement lens)
