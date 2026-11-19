---
name: The grader fails uncertain cases and critiques the rubric
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
A model grader puts the burden of proof on a pass: uncertain evidence fails, no partial credit. It also critiques the rubric, flagging assertions a wrong output would also pass and outcomes no assertion covers.

## Sources
- sources/repos/bmad-code-org__BMAD-METHOD.md: BMAD-METHOD bmad-eval grader.md; unmeasured

## History
- 2026-11-17 b117: created from the BMAD-METHOD repo study
- 2026-11-19 b169: moved from check-the-scoring-instrument to measure-checker-on-a-panel (consolidation): the grader flags assertions a wrong output would also pass, checking the checker against wrong candidates
