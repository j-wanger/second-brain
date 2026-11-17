---
name: Agent runs a read-only scorer on validation data; official scores log where it cannot write
kind: technique
attached_to:
  - {to: records-out-of-the-agents-reach, as: technique}
---
Give the agent a visible, read-only copy of the scoring logic to test against a validation set; official scores run the same logic against held-out data under a protected group and append to a log the agent cannot write.

## Sources
- sources/repos/METR__task-standard.md: METR task-standard Dockerfile; the authors note an executable submission can still exfiltrate data from protected paths; unmeasured

## History
- 2026-11-17 b98: created from the METR task-standard repo study
