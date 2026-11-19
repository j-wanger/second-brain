---
name: A 100-tool menu hurt a weaker model, not a stronger one
kind: finding
attached_to:
  - {to: consolidate-tools-by-task, as: mixed}
---
On 102 synthetic tasks, claude-3-5-haiku solved under half with all 100 tools and most with one causal tool per step; claude-sonnet-4 scored 1.0 with all tools. Keyword top-5 filtering lowered both.

## Sources
- sources/repos/R-Suresh__ToolChoiceConfusion.md: results/summary_by_model_method.csv; one run each at temperature 0, mock tools, 52 templated distractors; the one-tool filter works from hand-declared contracts matching the gold chains, close to an oracle
- conflicts with: retrieved-tools-beat-all-tools

## History
- 2026-11-17 b103: created from the ToolChoiceConfusion repo
- 2026-11-18 x: attached both for and against consolidate-tools-by-task; now one mixed attachment (owner ruling: mixed type)
