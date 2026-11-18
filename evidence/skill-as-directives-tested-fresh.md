---
name: Write a skill as directives and test it on a fresh agent
kind: technique
attached_to:
  - {to: skill-file-smells-persist, as: technique}
---
Write a skill as directives, cutting what the agent already knows; keep each file under 500 lines with references one level deep; then test it with a fresh agent on a realistic task, since the author knows too much.

## Sources
- sources/repos/hamelsmu__evals-skills.md: meta-skill.md; unmeasured

## History
- 2026-11-17 b130: created from the evals-skills repo study
