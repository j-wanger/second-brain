---
name: Replay a regretted auto-approval as a negative update
kind: technique
attached_to:
  - {to: self-correction-needs-external-signal, as: technique}
---
When an auto-approved action is followed by a denial, a failure report or a failed verification, replay it once as a negative classifier update that does not count toward the sample gate for switching to the learned policy.

## Sources
- sources/repos/tanjalshukla__HedwigCLI.md: SPEC.md regret.py and sc/run/apply_stage.py (unmeasured)

## History
- 2026-11-18 b158: created from the HedwigCLI repo study
