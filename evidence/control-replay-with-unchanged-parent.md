---
name: Replay a contested pair once more with the unchanged parent
kind: technique
attached_to:
  - {to: replay-diff-regression-noise-or-drift, as: technique}
---
Before calling a replay difference a regression, replay that task once more with the unchanged parent; if the control also diverges from the recording, count the pair as a pass on a noisy task.

## Sources
- sources/repos/lloydjf__ratchet.md: ratchet/orchestrator/controls.py; a diverging control is positive evidence the edit is not at fault; its result is in control-replays-removed-false-blocks

## History
- 2026-11-18 b138: created from the Ratchet repo study
