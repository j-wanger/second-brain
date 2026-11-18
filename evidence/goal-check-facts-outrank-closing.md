---
name: A goal check decides stops from harness facts, not the agent's closing message
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
At each stop under a goal, have a model decide from harness facts (open acceptance items, files edited with nothing run after, a check failing after the last change), which outrank the closing message.

## Sources
- sources/repos/qybaihe__mu.md: packages/kyrn-judge/src/goal/check.ts and kyrn/docs/features/goal-mode.md; a first version judging only the closing message was reported inaccurate by the user, not measured

## History
- 2026-11-18 b151: created from the mu repo study
