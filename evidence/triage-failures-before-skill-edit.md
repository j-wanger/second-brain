---
name: Triage each eval failure before editing a skill
kind: technique
attached_to:
  - {to: reflect-only-on-fixable-failures, as: technique}
---
Before editing a skill after eval failures, classify each failure as a skill defect, an invalid eval, an infrastructure error or uncertain; fix a wrong eval separately and re-run both skill versions on the corrected suite.

## Sources
- notes/items/gh-alibaba-skill-up.md: skills/skill-upper/SKILL.md Step 8; prose only, not enforced in code
- sources/repos/alibaba__skill-up.md: skill-upper SKILL.md step 1 separates a skill defect from an invalid eval, an infrastructure error and an uncertain outcome

## History
- 2026-11-17 b81: created from Alibaba's skill-up
- 2026-11-17 b112: Sources line from the skill-up repo study
