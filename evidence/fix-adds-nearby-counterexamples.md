---
name: A fix adds regression cases and nearby counterexamples
kind: technique
attached_to:
  - {to: lesson-states-the-class-not-the-case, as: technique}
---
When fixing a skill, add regression cases and nearby counterexamples, so the fix is not tailored to one prompt.

## Sources
- notes/items/gh-alibaba-skill-up.md: SKILL.md Step 8; prose only, not enforced in code
- sources/repos/alibaba__skill-up.md: skill-upper SKILL.md adds regression coverage and nearby counterexamples to tell a reusable fix from one tailored to a prompt

## History
- 2026-11-17 b81: created from Alibaba's skill-up
- 2026-11-17 f-b81: moved from bad-runs-become-regression-cases to lesson-states-the-class-not-the-case (verifier b81, log 12383): nearby counterexamples keep a fix from fitting one case and failing its siblings
- 2026-11-17 b112: Sources line from the skill-up repo study
