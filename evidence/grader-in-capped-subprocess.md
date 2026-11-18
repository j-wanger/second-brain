---
name: "Run the grader in a capped subprocess that scores 0 on failure"
kind: technique
attached_to:
  - {to: bound-guard-cost-on-hostile-input, as: technique}
---
Run the grader in its own subprocess with a 120 s timeout and a 4 GiB address-space cap; a timeout, crash or result over 64 MiB scores 0, and grader metadata over 256K characters is truncated.

## Sources
- sources/repos/preferencemodel__terminal-bench-4-karotte-port.md: grading.py GRADER_TIMEOUT_S, GRADER_MEMORY_BYTES, MAX_RESULT_BYTES, MAX_METADATA_CHARS; a grader failure is scored as an agent failure; unmeasured

## History
- 2026-11-18 b149: created from the Terminal-Bench Karotte port repo study
