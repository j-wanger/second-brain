---
name: Test a mid-conversation turn with a bracketed state prefix
kind: technique
attached_to:
  - {to: measure-rule-compliance-per-turn, as: technique}
---
Evaluate a multi-turn skill single-shot: prepend a bracketed state prefix placing the skill mid-workflow and stating what the user already said, so one input exercises a clarifying turn, a correction or a resume.

## Sources
- sources/repos/bmad-code-org__BMAD-METHOD.md: BMAD-METHOD bmad-eval run_evals.py and eval-format.md; only a case whose deliverable is the conversation arc needs real multi-turn; unmeasured

## History
- 2026-11-17 b117: created from the BMAD-METHOD repo study
