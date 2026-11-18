---
name: "Judge a grader on held labels, not on what its agent learns"
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Judge it on locked labelled items it never reads, not by how much the agent improves. Learning loops tolerate bad grades, so a grader passing everything can look as good.

## Sources
- notes/items/arxiv-org-abs-2610-11464.md: the evolved grader is selected on a ten-item anchored dev set and scored on a locked test set the verifier loop never reads, never on the agent's score
- notes/items/arxiv-org-abs-2609-35797.md: a lift moving every judged criterion in proportion looks exactly like real improvement at any grade resolution, so only outside evidence (gold labels, an independent judge, a person) can separate them (theory, unmeasured)

## History
- 2026-11-18 c: demoted from idea judge-grader-on-anchor-not-downstream: 'judge it on locked labelled items it never reads, not by how much the agent improves' is a narrower setting (a grader in a learning loop) of measure-checker-on-a-panel's 'Score it on hidden valid alternatives... and wrong candidates'.
