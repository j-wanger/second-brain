---
name: Reserve part of the output budget for stderr
kind: technique
attached_to:
  - {to: tool-output-states-its-limits, as: technique}
---
Cut tool output head-and-tail with a marker giving the omitted count, and reserve up to 25% of the character budget for stderr, since errors matter more; the default budget is 5000 characters, the reviewer's 3000.

## Sources
- sources/repos/iSEngLab__ReProAgent.md: src/tools/common.py truncate_output (unmeasured)

## History
- 2026-11-17 b131: created from the ReProAgent repo study
