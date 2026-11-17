---
name: A QA agent clicks through a generated site and judges by effects
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
To grade a generated website, an eval agent serves it, finds each element from a described trigger as a person would, not by hard-coded selectors, and passes an interaction only on an actual effect (DOM, modal or URL change).

## Sources
- sources/repos/ALEX-nlp__OpenSkillEval.md: web-design evaluation instruction; pass rates become weighted score dimensions beside judge-scored ones

## History
- 2026-11-17 b86: created from the OpenSkillEval repo note
