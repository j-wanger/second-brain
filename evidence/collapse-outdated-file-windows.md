---
name: Keep only the latest view of each file in history
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Track the file windows shown to the agent; keep the most recent window of each file and replace earlier windows of the same file with a line saying how many lines were omitted.

## Sources
- sources/repos/SWE-agent__SWE-agent.md: history_processors.py ClosedWindowHistoryProcessor (unmeasured)

## History
- 2026-11-17 b104: created from the SWE-agent repo study
