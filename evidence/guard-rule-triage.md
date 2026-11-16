---
name: Triage policy rules with named rejection reasons before building guards
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
Before turning rules into guards, reject those that are mis-bound, orchestration-level, from a foreign domain, vacuous permits, with nothing to guard, duplicates, or definitions rather than rules.

## Sources
- notes/items/arxiv-org-abs-2507-16459.md: the gen-spec-v2 design doc

## History
- 2026-11-16 b41: created from the ToolGuard paper
