---
name: Reject a result file not written after the run started
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Before reading a result file, such as a coverage report, check that its modification time is later than the start of the command that should have written it; otherwise reject it, so a stale report cannot count as success.

## Sources
- notes/items/gh-qodo-ai-qodo-cover.md: Qodo Cover coverage_processor.py verify_report_update()

## History
- 2026-11-16 b67: created from Qodo Cover
