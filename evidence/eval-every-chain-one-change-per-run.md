---
name: "Compare single architecture changes and cover touched chains where useful"
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
---
Where attributing an architecture change matters, single-change comparisons and eval tasks on the chains a change touches can help. Packages may be judged and credited together; flag single-repetition flips as possible noise.

## Sources
- notes/items/claude-com-resources-articles-building-agents-when-to-fold-subagents-into-your-m.md: the kit's SKILL.md, chain_coverage.py and compare.py; the post: without a score, a migration is a matter of opinion (unmeasured)
- sources/repos/anthropics__single-agent-loop-kit.md: chain_coverage.py exits 1 when a chain seen in a production trace has no eval task; compare.py flags single-rep flips, changed writes, changed routes, under 2 reps and differing models

## History
- 2026-11-16 b43: created from the fold-subagents post and its kit
- 2026-11-17 b114: Sources line from the single-agent-loop-kit repo
- 2026-11-27 evaluation closeout: statement and display name revised per evaluation/7 (sources/owner/2026-11-27-walkthrough-evaluation-7-attribution-and-cost.md; review/evaluation-7-idea-rewordings-2026-11-27.md); Atlas recording at the evaluation theme closeout.
