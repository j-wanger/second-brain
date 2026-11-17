---
name: Score each attribution axis apart, against the label and its accepted alternates
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Score agent, step and error mode each on its own, true if the prediction matches the label or any listed acceptable alternate; map each framework's native step index to the rendered step coordinate the judge saw.

## Sources
- sources/repos/ag2ai__whowhen_pro.md: whowhen_eval/score.py; the code calls the per-framework index mappings the load-bearing part (unmeasured)

## History
- 2026-11-17 b110: created from the Who&When Pro repo study
