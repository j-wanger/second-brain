---
name: Restate guidance at the request tail, after the cache
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
  - {to: stable-prefix-for-cache, as: technique}
---
Against instruction fade in long runs, re-state targeted guidance mid-run, on a cadence or when a condition is detected, as a request-scoped system prompt at the end of the request, after cache breakpoints, so the cached prefix stays valid.

## Sources
- sources/repos/pydantic__pydantic-ai.md: system_reminders capability and README; unmeasured

## History
- 2026-11-18 b150: created from the Pydantic AI repo study
