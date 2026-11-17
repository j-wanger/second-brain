---
name: "Score retention against without-rule and restated-rule conditions"
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
---
Probe under four conditions: full history with the rule, without it, compacted, and compacted with the rule restated. Report effective retention = (compacted - without)/(restated - without), removing the model's base rate.

## Sources
- notes/items/arxiv-org-abs-2608-11242.md: four-condition probe; one next turn only
- sources/repos/ZhiqiEliWang__compaction-integrity.md: the repo again; compliance probed by forced choice with a seeded option swap; effective retention unavailable where the probe model cannot read the uncompacted context

## History
- 2026-11-16 b42: created from the side-constraint compaction paper
- 2026-11-17 b109: Sources line from the compaction-integrity repo study
