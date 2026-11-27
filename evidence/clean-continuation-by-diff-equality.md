---
name: "Record whether a takeover kept the handoff diff, as a narrow diagnostic"
kind: technique
attached_to:
  - {to: score-resumption-after-handoff, as: technique}
---
As a narrow diagnostic, record whether a successor kept the handoff diff, changed only source files and passed validation, with diff sizes. An unchanged diff is neither required for nor proof of useful continuation.

## Sources
- sources/repos/anjilab__agent-handoff-debt.md: scoring.py clean_continuation; read in code, unmeasured

## History
- 2026-11-17 b113: created from the Handoff Debt repository
- 2026-11-27 evaluation closeout: statement and display name revised per evaluation/9 (sources/owner/2026-11-27-walkthrough-evaluation-9-recovery-and-handoff.md; review/evaluation-9-idea-rewordings-2026-11-27.md); Atlas recording at the evaluation theme closeout.
