---
name: Tell a judge its threshold is withheld on purpose
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Do not state a model judge's decision threshold, and say the omission is deliberate: tell it not to infer the threshold and to pick the band whose description fits, then a number inside it.

## Sources
- sources/repos/METR__inspect-agents.md: WITHHELD_THRESHOLD_NOTICE in action_monitor.py, added after three verdicts in one run guessed the threshold and scored exactly 3.0; effect of the notice unmeasured

## History
- 2026-11-17 b98: created from the METR inspect-agents repo study
