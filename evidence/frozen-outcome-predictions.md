---
name: Freeze per-episode outcome predictions before a candidate runs
kind: technique
attached_to:
  - {to: judge-a-change-by-its-measured-effect, as: technique}
---
Before a candidate runs, a separate analyst reads its proposal, code diff and a seeded sample of 8 failed and 4 successful parent episodes and predicts each outcome; frozen predictions are scored by weighted Brier against a parent-persistence baseline.

## Sources
- sources/repos/HuangShengZeBlueSky__dsh-harness-evolution.md: extensions/feedback/online_feedback.py and prediction_outcomes.py; predictions are analysis-only and change no adoption (unmeasured)

## History
- 2026-11-17 b95: created from the dsh-harness-evolution repo study
- 2026-11-17 f-b95: verifier b95 (log 13972): moved from ablation-ladder (frozen predictions score no baseline-plus-ingredient ladder) to judge-a-change-by-its-measured-effect: a candidate's stated reason is checked against measured per-episode outcomes
