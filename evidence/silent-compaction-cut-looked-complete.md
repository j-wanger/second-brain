---
name: A silent compaction cut made an agent act on output that looked complete
kind: finding
attached_to:
  - {to: tool-output-states-its-limits, as: evidence+}
---
One reported case: a compaction rule matched one part of a compound command and dropped another part's output line with no marker, so an agent acted on output that looked complete.

## Sources
- notes/items/gh-vincentkoc-tokenjuice.md: tokenjuice issue #203 (grep; dig lost its dig line); fixed by sending compound commands to the generic fallback; a single issue report

## History
- 2026-11-17 b83: created from tokenjuice
