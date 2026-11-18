---
name: Compact trace export marks each cut output
kind: technique
attached_to:
  - {to: tool-output-states-its-limits, as: technique}
---
Export agent traces compactly but mark each cut: a file-read output becomes a marker with its original length, a duplicate becomes a reference to another event, and a unique long output is cut to 4,096 code units.

## Sources
- sources/repos/open-inspect__background-agents.md: docs/TRACE_EXPORT.md; per-step usage is raw harness data, not comparable across harnesses (unmeasured)

## History
- 2026-11-18 b146: created from the Open-Inspect repo study
