---
name: Filter training trajectories with format and completeness checks
kind: technique
attached_to:
  - {to: mix-agent-training-data, as: technique}
---
Before fine-tuning on agent trajectories, one pipeline rejected bad tool-call formatting, required a thought on at least 80% of tool calls and checked that each conversation ended properly; the thought quota is that pipeline's choice, not a rule.

## Sources
- notes/items/arxiv-org-abs-2510-24702.md: Section 4 and the repo's quality-control script, lines 268-301

## History
- 2026-11-17 b76: created from the Agent Data Protocol paper
- 2026-11-27 improving-the-harness closeout: statement revised per improving-the-harness/2 (sources/owner/2026-11-27-walkthrough-improving-the-harness-2-scaffold-and-model.md; review/improving-the-harness-2-idea-rewordings-2026-11-27.md); Atlas recording at the improving-the-harness theme closeout.
