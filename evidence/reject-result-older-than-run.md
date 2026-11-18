---
name: Reject a result file not written after the run started
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Before reading a result file, such as a coverage report, check that its modification time is later than the start of the command that should have written it; otherwise reject it, so a stale report cannot count as success.

## Sources
- notes/items/gh-qodo-ai-qodo-cover.md: Qodo Cover coverage_processor.py verify_report_update()
- sources/repos/qodo-ai__qodo-cover.md: coverage_processor.py warns when the report's modification time is not later than the test command's start

## History
- 2026-11-16 b67: created from Qodo Cover
- 2026-11-18 b150: Sources line from the Qodo Cover repo study; statement unchanged
