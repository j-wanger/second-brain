---
name: Rules survived one compaction more often than matched facts
kind: finding
attached_to:
  - {to: persist-state-before-context-loss, as: evidence+}
---
Under one compaction, rules survived more often than matched facts: 27% vs 4% on one open model, 62% vs 14% for a frontier model held to a 150-token output cap.

## Sources
- notes/items/arxiv-org-abs-2608-11392.md: one cycle, synthetic 45k-token filler, one generation per input; the frontier model at normal budgets kept almost everything
- sources/repos/alanaqrawi__guardrail-survival-under-compaction.md: the paper and code; 45 conversations per condition, descriptive only

## History
- 2026-11-17 b84: created from the guardrail survival under self-summarization paper
- 2026-11-17 b111: Sources line from the guardrail-survival reproduction repo; statement unchanged
