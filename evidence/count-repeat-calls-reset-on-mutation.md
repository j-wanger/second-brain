---
name: Count repeated tool calls, resetting after any write
kind: technique
attached_to:
  - {to: score-process-from-the-log, as: technique}
---
Count a tool call with the same name and input on the same thread as a repeat; clear the record after any mutating tool, since the workspace may differ, and drop failed calls so retries are not counted.

## Sources
- sources/repos/intel__dokimi.md: context/trace.py

## History
- 2026-11-17 b132: created from the dokimi repository
