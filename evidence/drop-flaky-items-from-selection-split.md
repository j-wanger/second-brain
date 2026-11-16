---
name: Set aside items that flip across repeats of one fixed candidate
kind: technique
attached_to:
  - {to: judge-eval-by-signal-to-noise, as: technique}
---
Measure each item's flip rate across repeat runs of one fixed candidate, and down-weight or set aside the flakiest items from the selection split, leaving the audit split untouched.

## Sources
- notes/items/gh-allenai-signal-and-noise.md: proposed by the note after the repo's per-subtask signal-to-noise filter (snr/mask_analysis.py); worth it only once repeats show items flip

## History
- 2026-11-16 b20: created from the signal-and-noise repo
