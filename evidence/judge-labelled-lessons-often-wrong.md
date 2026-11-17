---
name: A memory's success labels came from a judge right under three quarters of the time
kind: finding
attached_to:
  - {to: self-correction-needs-external-signal, as: evidence+}
---
An agent memory labelled each run success or failure with a model judge reading only the trajectory; that judge was 72.7% accurate against ground truth, so lessons were written from wrong labels.

## Sources
- notes/items/arxiv-org-abs-2509-25140.md: ReasoningBank judge calibration; on SWE-bench the judge never sees the test result
- notes/items/gh-google-research-reasoning-bank.md: autoeval/evaluate_trajectory.py asks a model whether the run succeeded, with no ground truth

## History
- 2026-11-16 b50: created from ReasoningBank
- 2026-11-16 b60: Sources line from the ReasoningBank repo study; statement unchanged
