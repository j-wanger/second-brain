---
name: Verification independence graded I0 to I4 per risk level
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
  - {to: controls-follow-cost-level, as: technique}
---
Grade each verification claim by independence class, I0 to I4, and enforce a minimum class per risk level in code; a fresh model context counts as I1 at most, never as independent assurance.

## Sources
- sources/repos/Agile-V__agile_v_skills.md: docs/agile-v-runtime/08_INDEPENDENCE_CLASSES.md and contracts/semantics.py; the code maps L0 to I0 while the doc says I1 is acceptable for L0/L1

## History
- 2026-11-17 b87: created from the Agile V skills repo note
- 2026-11-19 b173: attached to controls-follow-cost-level as technique (owner cost-of-error decision); existing attachments kept
