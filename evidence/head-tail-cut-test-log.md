---
name: Cut long test logs to head and tail before an analyst reads them
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Before an analysis agent reads a test log over 600 lines, keep the first and last halves of a 600-line budget, numbered, with an omission marker; show the eval script without its test patch.

## Sources
- sources/repos/DeepSoftwareAnalytics__swe-factory.md: test_analysis_agent.py, MAX_LINE_NUM

## History
- 2026-11-17 b91: created from the SWE-Factory repository
