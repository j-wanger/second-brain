---
name: One trial cut by an output ceiling, scored zero, pulled an arm mean down
kind: finding
attached_to:
  - {to: grader-surfaces-uncertainty, as: evidence+}
---
One trial that overran a 32000-output-token CLI ceiling was recorded as an error with score 0.0, which dragged its arm's mean from 0.72 to 0.645.

## Sources
- sources/repos/sjarmak__codeprobe.md: docs/conventions/validity-triage.md; a single trial in one run; arm size not stated

## History
- 2026-11-18 b155: created from the codeprobe repo study
