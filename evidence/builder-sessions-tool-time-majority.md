---
name: Tools took most of unattended builder sessions' wall time
kind: finding
attached_to:
  - {to: judge-part-changes-by-whole-run, as: evidence+}
---
Across 40 unattended coding-agent builder sessions, 14.5 h of wall time split into 6.25 h model (43%) and 8.44 h tool (58%), residual about -1%; nearly all tool time was shell, and test runs about 15 to 19%.

## Sources
- notes/items/gh-uw-syfi-tracelab.md: a one-off reader over one setup's recorded durations; command-head grouping is crude and likely wrong for compound commands

## History
- 2026-11-16 b47: created from the TraceLab repository study
