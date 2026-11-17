---
status: dropped
dropped_why: "verifier fix-b79, logs 12549 and 12550: a pooled AUROC with no within-task score does not support judge-run-monitors-within-task; kept there as the case to avoid, as f-b74 did for failed-runs-longer-pooled"
name: A classifier trained on outcome labels predicted run failure from trace features
kind: finding
attached_to:
  - {to: judge-run-monitors-within-task, as: evidence+}
---
Per-state and five surprise features from a directly-follows automaton fed a 200-tree gradient-boosted classifier trained on outcome labels; it predicted failure at AUROC 0.94 on tau2 telecom and about 0.80 on SWE-agent.

## Sources
- notes/items/arxiv-org-abs-2608-23670.md: paper Sec. 4.3; needs labels and a trained classifier, not model-free; a pooled AUROC with no within-task score, so by this idea it may partly measure task difficulty

## History
- 2026-11-17 b75: created from the agent-trace automata paper
- 2026-11-17 f-b75: moved from the dropped failure-prediction-needs-outcome-labels to judge-run-monitors-within-task (verifier b75, log 11546: a pooled AUROC is read against that idea); Sources gloss says so
- 2026-11-17 f-fix-b79: dropped (verifier fix-b79, logs 12549 and 12550: a pooled AUROC with no within-task score does not support judge-run-monitors-within-task; kept there as the case to avoid, as f-b74 did for failed-runs-longer-pooled)
