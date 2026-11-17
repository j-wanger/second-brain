---
name: Check a chart's data from the code that drew it, apart from its looks
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
Grade a rendered artifact in two stages: an eval agent reads the generating agent's code and trajectory to check the data it plotted against the ground-truth source, while a vision judge scores only visual dimensions from the image.

## Sources
- sources/repos/ALEX-nlp__OpenSkillEval.md: data-visualization evaluation instruction and dataviz-eval README; overall is the mean of 4 dimension scores

## History
- 2026-11-17 b86: created from the OpenSkillEval repo note
