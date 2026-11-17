---
name: Set aside items that flip across repeats of one fixed candidate
kind: technique
attached_to:
  - {to: judge-eval-by-signal-to-noise, as: technique}
---
Measure each item's flip rate across repeat runs of one fixed candidate, and down-weight or set aside the flakiest items from the selection split, leaving the audit split untouched.

## Sources
- notes/items/gh-allenai-signal-and-noise.md: proposed by the note after the repo's per-subtask signal-to-noise filter (snr/mask_analysis.py); worth it only once repeats show items flip
- notes/items/arxiv-org-abs-2609-24928.md: the note proposes rerunning the unchanged champion and bucketing each item by catch count (always, sometimes, never), weighting discordances on sometimes-caught items as weaker evidence

## History
- 2026-11-16 b20: created from the signal-and-noise repo
- 2026-11-17 b77: Sources line from the subset selection paper
