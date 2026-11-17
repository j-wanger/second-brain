---
name: Single-run paired cells flip often, in both directions
aliases: [discordant cells, run-to-run flips]
kind: finding
attached_to:
  - {to: small-gaps-need-intervals, as: evidence+}
---
Across 980 paired single-run cells per configuration, about 30% were discordant, split almost evenly (163 up, 150 down, 667 tied, p=0.50); 78 to 117 cells per configuration swung 20 points or more.

## Sources
- notes/items/gh-controllablemodel-swe-skills-bench.md: a count from the released result files of SWE-Skills-Bench, not from the paper; no repeat run exists to separate skill effect from noise
- notes/items/arxiv-org-abs-2603-15401.md: the paper reports 69% of pairs identical with and without the skill; each arm ran once
- sources/repos/ControllableModel__SWE-Skills-Bench.md: one Haiku configuration's cells CSV: one skill moved +75.00 pp on one requirement and -63.10 pp on another; rows picked by the note author

## History
- 2026-11-16 b8: created from SWE-Skills-Bench
- 2026-11-16 b30: Sources line from the SWE-Skills-Bench paper; statement unchanged
- 2026-11-17 b91: Sources line added, from the SWE-Skills-Bench repository
