---
name: Symbol-level edits cost more on small changes, less on rewrites and renames
kind: finding
attached_to:
  - {to: tool-interface-is-context, as: evidence+}
---
Against substring edits, symbol-level edits sent about 4.5x more payload for a 1-line change but about 2x less for a 55-line rewrite and 8x less for a 4-file rename. Vendor self-evaluation, one 26K-line codebase, one shot.

## Sources
- sources/repos/oraios__serena.md: docs/04-evaluation/030_results/010_cc_on_tianshou.md; run by the tool's own agent, JetBrains backend only; the methodology says a second run could differ

## History
- 2026-11-18 b147: created from the Serena repo study
