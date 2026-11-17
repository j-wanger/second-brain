---
name: Filter training trajectories with format and completeness checks
kind: technique
attached_to:
  - {to: mix-agent-training-data, as: technique}
---
Before fine-tuning on agent trajectories, reject ones with bad tool-call formatting, require a thought on at least 80% of tool calls, and check that each conversation ends properly.

## Sources
- notes/items/arxiv-org-abs-2510-24702.md: Section 4 and the repo's quality-control script, lines 268-301

## History
- 2026-11-17 b76: created from the Agent Data Protocol paper
