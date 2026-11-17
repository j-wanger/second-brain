---
name: Plan the assertion that fails before the fix and passes after
kind: technique
attached_to:
  - {to: checker-sees-intent-not-code, as: technique}
---
Before writing a reproduction test, specify the trigger, the minimal input and the assertion that fails on buggy code but passes on fixed code, describing correct behaviour after the fix, not current behaviour.

## Sources
- notes/items/arxiv-org-abs-2607-09123.md: ReProAgent's test-planning prompt; its ablation effect was small (see repro-loop-ablation-execution-dominates)

## History
- 2026-11-16 b56: created from ReProAgent
