---
name: State the smallest change, compare like for like, keep the original if no win
kind: technique
attached_to:
  - {to: select-changes-with-the-deployed-agent, as: technique}
---
Before editing, state the smallest change and the behaviour it should change; compare original and candidate under identical engine, model, inputs and judges, repeating on intermittent outcomes; accept only without regressions, and keeping the original is a valid outcome.

## Sources
- notes/items/gh-alibaba-skill-up.md: SKILL.md Step 8; prose only, not enforced in code
- sources/repos/alibaba__skill-up.md: skill-upper SKILL.md steps 4-6, same engine, model, environment, inputs and judges; full suite; keeping the original is valid

## History
- 2026-11-17 b81: created from Alibaba's skill-up
- 2026-11-17 b112: Sources line from the skill-up repo study
