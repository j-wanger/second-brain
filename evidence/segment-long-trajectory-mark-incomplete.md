---
name: Read long trajectories in fixed segments and say when a read was cut
kind: technique
attached_to:
  - {to: tool-output-states-its-limits, as: technique}
---
Split an over-long trajectory into segments of exactly the byte budget, with notes per segment. A truncated view reserves the marker's bytes before splitting head and tail, and a read counts as complete only when kept bytes equal original bytes.

## Sources
- sources/repos/abundant-ai__swe-marathon.md: scripts/audit_common.py; reserving no marker bytes deleted the whole tail, and dividing by a capped count made segments larger than any context window; a cut read is never labelled complete (unmeasured)

## History
- 2026-11-17 b110: created from the swe-marathon repo study
