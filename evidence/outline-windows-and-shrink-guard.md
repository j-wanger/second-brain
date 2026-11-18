---
name: Read large pages in windows and refuse shrinking writes
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
Serve a large page as an outline plus bounded windows with a next cursor, since a harness cuts tool results at about 25k tokens; refuse a write shrinking a large page below half, usually a window sent back.

## Sources
- sources/repos/garrytan__gbrain.md: docs/guides/windowed-reads.md and src/core/persistence/large-page-guard.ts

## History
- 2026-11-17 b126: created from the gbrain repo study
