---
name: A behaviour-gated merge avoided disasters but did not beat no merge
kind: finding
attached_to:
  - {to: merge-variants-by-behaviour, as: evidence-}
---
A multi-threshold behavioural merge gate kept every paired result above -10 pp but did not reliably beat no merge (one model: -4.22 on one dataset, -1.45 on another); its thresholds were tuned on the same benchmarks' test regressions.

## Sources
- notes/items/arxiv-org-abs-2610-34027.md: section 6, adaptive_merge.py; tuning on test regressions read in code by the note, so the gate is unlikely to transfer

## History
- 2026-11-16 b63: created from the GEPA merge diagnostic
