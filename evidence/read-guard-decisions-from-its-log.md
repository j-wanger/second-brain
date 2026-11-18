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
- 2026-11-18 b164: Sources line from the AmPermBench repo study
- 2026-11-18 f-b164: AmPermBench repo-study line removed (verifier b164, log 21735): a paper and its own repo are one source, and the paper note already cites this trace.py; the code's use of permission_denials is held in the log for the owner as a correction of the note line
