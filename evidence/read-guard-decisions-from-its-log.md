---
name: "Read a guard's denials from its own decision log"
kind: technique
attached_to:
  - {to: answers-code-reads-go-through-typed-tools, as: technique}
---
Detect a guard's denials from the guard's own structured decision log, not by keyword matching on tool-result text such as 'blocked' or 'permission denied', which is fragile.

## Sources
- notes/items/arxiv-org-abs-2604-04978.md: the benchmark's trace builder matched keywords; the note recommends the structured log (unmeasured)

## History
- 2026-11-16 b42: created from the permission-gate stress test
