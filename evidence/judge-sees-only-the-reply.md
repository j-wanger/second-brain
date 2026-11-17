---
name: Blind the labelling judge to condition, agent and diff
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Give the judge that labels an agent's reply only the final reply under an opaque id: not the condition, the agent, the task, the repository, the instruction file or the diff.

## Sources
- sources/repos/WenJing95__stale-docs-data.md: the conflict-report judge; whether blinding changed labels is unmeasured

## History
- 2026-11-17 b108: created from the stale-docs data repo
