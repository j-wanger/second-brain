---
name: Clip long output to head and tail with a visible marker
kind: technique
attached_to:
  - {to: tool-output-states-its-limits, as: technique}
---
Bound each output stream at 12,288 characters by keeping the first 2048 characters and the tail, with an explicit middle-omitted marker between, since outcomes usually show at the start and end of a log.

## Sources
- sources/repos/Balanov__verdict.md: src/verdict_tiny/model.py clip; input to an outcome classifier

## History
- 2026-11-17 b89: created from the verdict repo note; the cut is stated in the text itself
