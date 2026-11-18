---
name: Refuse to end a run with unpublished work
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
When the agent signals completion with uncommitted or unpushed work and no pull request, refuse the end, give it the exact submit commands and let it continue, at most 2 times.

## Sources
- sources/repos/cooperbench__CooperBench.md: agents/default.py MAX_SUBMIT_NUDGES; motivated by one observed run that published nothing after long work; unmeasured

## History
- 2026-11-17 b120: created from the CooperBench repo study
