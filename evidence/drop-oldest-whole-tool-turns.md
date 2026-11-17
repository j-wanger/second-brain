---
name: Trim history by whole tool-call turns, oldest first
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Past a character budget, keep the first task messages, group each tool call with its results as one unit, drop the oldest units but keep some recent ones, and insert a notice that effects remain in the workspace.

## Sources
- sources/repos/OpenHands__benchmarks.md: miniswe-context-model history.py, 500,000-character default, first 2 messages and at least 8 recent units kept; unmeasured

## History
- 2026-11-17 b100: created from the OpenHands benchmarks repo study
