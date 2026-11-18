---
name: Removing a short QA project document sharply cut bugs found
kind: finding
attached_to:
  - {to: diff-only-review-misses-outside-knowledge, as: evidence+}
---
Removing the QA-oriented project document (features, key state variables, interaction surface) from a web-app testing agent's input dropped bug recall and precision by more than five run-to-run standard deviations.

## Sources
- notes/items/arxiv-org-abs-2609-00081.md: CAT Appendix C; the ablation ran once and exact values were not recoverable

## History
- 2026-11-17 b79: created from the CAT web-app testing benchmark; telling the tester where state and interactions live is a located target
- 2026-11-17 f-b79: dropped (verifier b79, log 12180: a project document describing features and state is task context for a tester, not a located edit target; no idea states that a testing agent needs such a description (store_gap))
- 2026-11-17 f-fix-b83: restored and attached as evidence+ to the new idea tester-gets-app-description (verifier fix-b83, log 12994): a plainly stated, measured ablation was dropped on a 'no idea covers this' store_gap, which makes the outcome new
