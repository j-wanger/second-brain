---
name: A very lossy log cut made the model confidently wrong
kind: finding
attached_to:
  - {to: reduce-bulky-input-before-the-model-reads-it, as: mixed}
---
A log reducer cutting to about 810 tokens gave a 0.133 confident-error rate single-shot, about 1 in 8 cases, against 0.000 for the raw log and the top hybrid; in an agent loop it fell to 5.7%.

## Sources
- sources/repos/eyuansu62__LogDx.md: technical report, rtk-log; 35 cases; a confident error is confidence of 0.70 or more with a forbidden claim or low match, as this repo's evaluator defines it

## History
- 2026-11-17 b124: created from the LogDx repo study
- 2026-11-19 b169: moved from keep-loaded-context-small to reduce-bulky-input-before-the-model-reads-it (consolidation): member of the new idea reduce-bulky-input-before-the-model-reads-it
