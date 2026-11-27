---
name: "Replay a contested pair with the unchanged parent where useful"
kind: technique
attached_to:
  - {to: replay-diff-regression-noise-or-drift, as: technique}
---
Where a replay difference may be noise, replaying the task with the unchanged parent is one diagnostic. A diverging control marks the pair noisy or uncertain; it does not by itself clear the candidate.

## Sources
- sources/repos/lloydjf__ratchet.md: ratchet/orchestrator/controls.py; a diverging control is positive evidence the edit is not at fault; its result is in control-replays-removed-false-blocks

## History
- 2026-11-18 b138: created from the Ratchet repo study
- 2026-11-27 evaluation closeout: statement and display name revised per evaluation/7 (sources/owner/2026-11-27-walkthrough-evaluation-7-attribution-and-cost.md; review/evaluation-7-idea-rewordings-2026-11-27.md); Atlas recording at the evaluation theme closeout.
