---
name: Erosion and verbosity rose in most agent trajectories
kind: finding
attached_to:
  - {to: passing-code-still-erodes, as: evidence+}
---
On 36 problems (196 checkpoints, 15 agents), the best agent passed 14.8% of checkpoints; erosion rose in 77% of trajectories, verbosity in 75.5%. Agent code was 2.0x more eroded and 2.3x more verbose than 473 human repos.

## Sources
- notes/items/gh-sprocketlab-slop-code-bench.md: SlopCodeBench arXiv abstract (v2) as read by the note; full paper not read
- notes/items/arxiv-org-abs-2603-24755.md: SlopCodeBench paper section 3 (v2); also reports agents degrade 5 to 7x faster per checkpoint than humans
- sources/repos/godagoo__slopcheck-deslop.md: the README restates the paper: agents about twice as eroded as 473 human repositories, erosion rising in 77% of trajectories; orientation, not thresholds

## History
- 2026-11-16 b15: created from the SlopCodeBench repo study
- 2026-11-16 b51: Sources line from the SlopCodeBench paper; statement unchanged
- 2026-11-17 b128: Sources line from the slopcheck repo study
