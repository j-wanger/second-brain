---
name: History recall tools have hard bounds and cursors
kind: technique
attached_to:
  - {to: tool-output-states-its-limits, as: technique}
---
Bound history-recall tools: queries of at most 512 characters, 20 matches per page and 32 KiB per response, with cursors for more; fail explicitly when a scan or response limit is reached instead of continuing unbounded work.

## Sources
- sources/repos/narumiruna__pi-extensions.md: pi-context-management recall-context.ts and docs; unmeasured

## History
- 2026-11-18 b143: created from the pi-extensions repo study
- 2026-11-19 b169: moved from keep-loaded-context-small to tool-output-states-its-limits (consolidation): recall tools fail explicitly at their limits
