---
name: Routing after a few weak-model turns beat routing on the task text
kind: finding
attached_to:
  - {to: route-on-early-turn-evidence, as: evidence+}
---
On a 100-instance held-out SWE-bench Verified slice, Route-AUC rose from 0.627 (K=0) to 0.780 (K=2) for deepseek-v3.2 escalating to gemini-3-pro, and from 0.565 to 0.709 (K=4) for gpt-5-mini; value-head AUROC stayed 0.59 to 0.62.

## Sources
- notes/items/arxiv-org-abs-2607-00053.md: SWE-Router Table 2; no confidence intervals

## History
- 2026-11-17 b75: created from SWE-Router
