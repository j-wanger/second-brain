---
name: Recompute every number in a generated report from the source data
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
Grade a generated data report with an eval agent that writes and runs code to recompute each number it states from the source data, flags conclusions not traceable to data, and maps the correct fraction to fixed bands.

## Sources
- sources/repos/ALEX-nlp__OpenSkillEval.md: report-generation evaluation instruction; 95% or more correct scores 5, under 40% scores 1

## History
- 2026-11-17 b86: created from the OpenSkillEval repo note
