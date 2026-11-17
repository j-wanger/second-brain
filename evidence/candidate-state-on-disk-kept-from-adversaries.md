---
name: Keep each candidate's state on disk, out of adversary prompts
kind: technique
attached_to:
  - {to: checker-sees-intent-not-code, as: technique}
---
Keep each candidate's state in its own file on disk and take one candidate at a time through the kill rounds, so reasoning written before a kill stays out of the adversaries' prompts.

## Sources
- notes/items/arxiv-org-abs-2604-19049.md: Refute-or-Promote strat.md rules 1-4 and 9
- sources/repos/abhinavagarwal07__refute-or-promote.md: the published strat.md; candidate queue and analyzed list in files, one folder per candidate, sub-agent outputs archived, kill rounds never batched across candidates

## History
- 2026-11-16 b51: created from Refute-or-Promote
- 2026-11-17 b110: Sources line from the refute-or-promote repo
