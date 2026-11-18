---
name: Cap what a tool prints, never what it examines
kind: technique
attached_to:
  - {to: tool-output-states-its-limits, as: technique}
---
Cap tool results by default (200 events) and attach a cost hint: bytes, how many oldest entries were dropped, and how to scope the query. Detection runs over the uncapped window, so trimming for tokens never hides a finding.

## Sources
- sources/repos/reticlehq__reticle.md: server/src/portal/session/output-budget.ts (unmeasured)

## History
- 2026-11-18 b152: created from the Reticle repo study
