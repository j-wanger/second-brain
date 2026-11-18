---
name: "Read a guard's denials from its own decision log"
kind: technique
attached_to:
  - {to: answers-code-reads-go-through-typed-tools, as: technique}
---
Detect a guard's denials from the guard's own structured decision log, not by keyword matching on tool-result text such as 'blocked' or 'permission denied', which is fragile.

## Sources
- notes/items/arxiv-org-abs-2604-04978.md: the benchmark's trace builder matched keywords; the note recommends the structured log (unmeasured)
- sources/repos/yan5ui__cc-auto-mode-measurement.md: repo study of the same benchmark: trace.py counts a proposal blocked if its tool_use_id is in the result's permission_denials field or in text-matched denials; an unmatched one is an invalid trace (unmeasured)

## History
- 2026-11-16 b42: created from the permission-gate stress test
- 2026-11-18 b164: Sources line from the AmPermBench repo study
