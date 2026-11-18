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
  - {to: graded-verdicts-when-judge-is-reward, type: overlaps, why: "shared: a judge driving optimization needs evidence from outside its verdicts; differs: this one is about how to rate the grader, that one about the verdict scale"}
status: dropped
demoted_to: judge-grader-on-anchor-not-downstream
---
Applied to a grader that drives an agent's learning: judge it on locked labelled items it never reads, not by how much the agent improves. Learning loops tolerate bad grades, so a grader passing everything can look as good.

## Implementations
- notes/items/arxiv-org-abs-2610-11464.md: the evolved grader is selected on a ten-item anchored dev set and scored on a locked test set the verifier loop never reads, never on the agent's score
- notes/items/arxiv-org-abs-2609-35797.md: a lift moving every judged criterion in proportion looks exactly like real improvement at any grade resolution, so only outside evidence (gold labels, an independent judge, a person) can separate them (theory, unmeasured)

## History
- 2026-11-16 b56: created from the evolved-grader paper as a child of measure-checker-on-a-panel; it adds that the agent's improvement is not evidence of the grader's quality
- 2026-11-17 b82: refined with Binarization Flattens the Score Space; overlaps relation from graded-verdicts-when-judge-is-reward; statement unchanged
- 2026-11-18 c: demoted to technique judge-grader-on-anchor-not-downstream on measure-checker-on-a-panel: 'judge it on locked labelled items it never reads, not by how much the agent improves' is a narrower setting (a grader in a learning loop) of measure-checker-on-a-panel's 'Score it on hidden valid alternatives... and wrong candidates'.
