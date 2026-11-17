---
name: Treat a checker's missing report as did not run
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
Have the checker write a report state, complete or incomplete, and have every caller treat a missing report as did not run, never as clean.

## Sources
- notes/items/gh-betterleaks-betterleaks-issues-347.md: v2 writes scan.state; a fatal error before the report opens writes none
- notes/items/gh-winnin-farol.md: unread code gives unknown, never a pass, and a missing report never counts as passing

## History
- 2026-11-16 b44: created from betterleaks issue 347 and PR 345; did-not-run stays apart from pass and fail
- 2026-11-17 b85: Sources line from farol
