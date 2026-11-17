---
name: A classifier trained on outcome labels predicted run failure from trace features
kind: finding
attached_to:
  - {to: failure-prediction-needs-outcome-labels, as: evidence+}
---
Per-state and five surprise features from a directly-follows automaton fed a 200-tree gradient-boosted classifier trained on outcome labels; it predicted failure at AUROC 0.94 on tau2 telecom and about 0.80 on SWE-agent.

## Sources
- notes/items/arxiv-org-abs-2608-23670.md: paper Sec. 4.3; needs labels and a trained classifier, not model-free

## History
- 2026-11-17 b75: created from the agent-trace automata paper
