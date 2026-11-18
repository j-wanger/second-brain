---
name: One budget scope records every model call and throws past the cap
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Scope every model call through one gateway budget tracker held in async-local context, so each call records its cost without a per-call seam; recording throws once cumulative spend passes the cap.

## Sources
- sources/repos/garrytan__gbrain.md: src/core/budget/budget-tracker.ts

## History
- 2026-11-17 b126: created from the gbrain repo study
