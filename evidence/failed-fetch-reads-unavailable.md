---
name: A failed fetch is reported unavailable, never healthy
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
In an agent's status report, a field whose fetch failed is shown as unavailable this cycle, never as healthy: a missing signal is never a green signal.

## Sources
- sources/repos/anthropics__oncall-kit.md: CLAUDE.md rule 18, the missing-signal rule: a failed fetch makes its field "unavailable this cycle", not "healthy"

## History
- 2026-11-17 b114: created from the oncall-kit repo study
