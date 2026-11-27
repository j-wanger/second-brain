---
name: "Measure item flakiness without discarding important variability"
kind: technique
attached_to:
  - {to: judge-eval-by-signal-to-noise, as: technique}
---
Measure each item's flip rate across repeat runs of one fixed candidate. Flakiness can inform how a selection split is weighted, but important real variability is not set aside merely to clean rankings; the audit split stays untouched.

## Sources
- notes/items/gh-allenai-signal-and-noise.md: proposed by the note after the repo's per-subtask signal-to-noise filter (snr/mask_analysis.py); worth it only once repeats show items flip
- notes/items/arxiv-org-abs-2609-24928.md: the note proposes rerunning the unchanged champion and bucketing each item by catch count (always, sometimes, never), weighting discordances on sometimes-caught items as weaker evidence

## History
- 2026-11-16 b20: created from the signal-and-noise repo
- 2026-11-17 b77: Sources line from the subset selection paper
- 2026-11-27 evaluation closeout: statement and display name revised per evaluation/6 (sources/owner/2026-11-27-walkthrough-evaluation-6-uncertainty-and-evidence.md; review/evaluation-6-idea-rewordings-2026-11-27.md); Atlas recording at the evaluation theme closeout.
