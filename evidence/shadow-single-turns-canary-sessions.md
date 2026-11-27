---
name: "One approach shadows single-turn parts and tests whole sessions by other suitable means"
kind: technique
attached_to:
  - {to: stage-harness-change-live, as: technique}
---
A shadow run of a multi-turn agent diverges from the live conversation after the first differing response. One approach shadows single-turn parts with tools stubbed or read-only, and uses simulations, isolated tests or authorized canaries for whole sessions.

## Sources
- sources/web/arize-com-glossary-shadow-deployment.md: vendor glossary with no author, date or data; states the mechanism without measuring it

## History
- 2026-11-24 b189: created from Arize's shadow deployment glossary entry, against stage-harness-change-live
- 2026-11-27 improving-the-harness closeout: statement and display name revised per improving-the-harness/7 (sources/owner/2026-11-27-walkthrough-improving-the-harness-7-rollout-and-recovery.md; review/improving-the-harness-7-idea-rewordings-2026-11-27.md); Atlas recording at the improving-the-harness theme closeout.
