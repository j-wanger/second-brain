---
name: Give a judge only the context its verdict needs
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Feed a model judge only what its decision needs, such as the retrieved context and the answer for a faithfulness check, and for long documents only the relevant snippet rather than the whole document.

## Sources
- sources/repos/hamelsmu__evals-skills.md: skills/write-judge-prompt/SKILL.md; unmeasured

## History
- 2026-11-17 b130: created from the evals-skills repo study
