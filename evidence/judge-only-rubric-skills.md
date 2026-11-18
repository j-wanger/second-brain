---
name: Give the judge its long rubric as a skill
kind: technique
attached_to:
  - {to: small-always-loaded-layer, as: technique}
---
Package a long grading rubric as a skill installed only for the judge, loaded on demand through the engine's own skill mechanism and kept out of the evaluated agent; the judge prompt requires loading each one before grading.

## Sources
- sources/repos/alibaba__skill-up.md: proposal 0002 and agent_judge.go; isolation keeps the rubric from polluting the measured capability

## History
- 2026-11-17 b112: created from the skill-up repo study
