---
name: Accuracy on single decisions did not predict closed-loop success
kind: finding
attached_to:
  - {to: open-output-over-multiple-choice, as: evidence+}
  - {to: cost-beside-accuracy, as: evidence+}
---
On typed agent decisions, large fast probability-returning models matched fast closed LLMs at a quarter of the latency, and a reasoning LLM was most accurate at about 70x cost; yet step accuracy did not predict closed-loop success.

## Sources
- notes/items/arxiv-org-abs-2610-21244.md: section 5; one sample per request, so run-to-run variance is not measured

## History
- 2026-11-16 b18: created from System1-Arena
