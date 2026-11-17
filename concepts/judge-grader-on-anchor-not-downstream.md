---
name: Judge a grader on held labels, not on what its agent learns
aliases: [locked anchor for graders, downstream lift is not grader quality]
kind: principle
parent: measure-checker-on-a-panel
hubs:
  - {hub: unchecked-verdicts, role: primary}
  - {hub: misleading-scores, role: also}
relations:
  - {to: keep-detectors-out-of-the-objective, type: supports, why: "both keep the check that judges a grader or detector apart from the optimized score"}
---
Applied to a grader that drives an agent's learning: judge it on locked labelled items it never reads, not by how much the agent improves. Learning loops tolerate bad grades, so a grader passing everything can look as good.

## Implementations
- notes/items/arxiv-org-abs-2610-11464.md: the evolved grader is selected on a ten-item anchored dev set and scored on a locked test set the verifier loop never reads, never on the agent's score

## History
- 2026-11-16 b56: created from the evolved-grader paper as a child of measure-checker-on-a-panel; it adds that the agent's improvement is not evidence of the grader's quality
