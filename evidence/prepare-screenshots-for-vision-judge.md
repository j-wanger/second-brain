---
name: Prepare what a vision judge sees before it scores
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Before a vision judge scores a rendered page, disable chart animations, wait for a stable render, send a downscaled full-page overview plus native-resolution detail shots, and tell the judge which is which and that edge cuts are capture artifacts.

## Sources
- sources/repos/ALEX-nlp__OpenSkillEval.md: report-eval vlm_judge_ext.py; overview capped at 8000 px tall; temperature 0

## History
- 2026-11-17 b86: created from the OpenSkillEval repo note
