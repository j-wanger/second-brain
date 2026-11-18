---
name: Rule residues after compaction let the forbidden action through
kind: finding
attached_to:
  - {to: persist-state-before-context-loss, as: evidence+}
  - {to: enforce-advice-at-action-points, as: evidence+}
---
About a fifth of rules became residues naming the target but not the restricted action; on replay these let the forbidden action through in 73% and 94% of conclusive cases, and intact rules in 23% and 38%.

## Sources
- notes/items/arxiv-org-abs-2608-11392.md: two small open models; compliance judged by a model with a greedy regex parse; synthetic setting
- sources/repos/alanaqrawi__guardrail-survival-under-compaction.md: the paper and replay code; 32 of 77 residue cases inconclusive, single generations, small open replay models

## History
- 2026-11-17 b84: created from the guardrail survival under self-summarization paper
- 2026-11-17 b111: Sources line from the guardrail-survival reproduction repo; statement unchanged
