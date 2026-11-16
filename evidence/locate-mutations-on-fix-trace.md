---
name: Plant mutations where the failing tests run
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Limit mutation to files the reference fix touched, laying the fail-to-pass test trace on the call graph. In an ablation, 15% of mutants tripped a fail-to-pass test without this step and 69% with it.

## Sources
- notes/items/aclanthology-org-2026-findings-acl-1976.md: SWE-Mutation Locate, sec 3.1.2 and App. D.1

## History
- 2026-11-16 b25: created from SWE-Mutation
