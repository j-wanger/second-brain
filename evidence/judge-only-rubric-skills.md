---
name: Give the judge its long rubric as a skill
kind: technique
attached_to:
  - {to: freeze-memory-before-scoring, as: technique}
---
Package a long grading rubric as a skill installed only for the judge, loaded on demand through the engine's own skill mechanism and kept out of the evaluated agent; the judge prompt requires loading each one before grading.

## Sources
- sources/repos/alibaba__skill-up.md: proposal 0002 and agent_judge.go; isolation keeps the rubric from polluting the measured capability

## History
- 2026-11-17 b112: created from the skill-up repo study
- 2026-11-19 b169: moved from keep-loaded-context-small to freeze-memory-before-scoring (consolidation): keeping the grading rubric installed only for the judge stops test information reaching the evaluated agent
