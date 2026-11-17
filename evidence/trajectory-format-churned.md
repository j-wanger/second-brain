---
name: A shared trajectory format was replaced within months
kind: finding
attached_to:
  - {to: mix-agent-training-data, as: evidence-}
---
A trajectory-format project replaced its own schema with another within about eight months; that successor's versions already differ across repositories (v1.7 against v1.8), and its validator rejects every version but its own, so pinned converters need upkeep.

## Sources
- notes/items/arxiv-org-abs-2510-24702.md: ADP repo PR #256 moved to ATIF-v1.7 while Harbor is on ATIF-v1.8

## History
- 2026-11-17 b76: created from the Agent Data Protocol paper
