---
name: Split a cost change into per-turn price and workload
kind: technique
attached_to:
  - {to: cost-beside-accuracy, as: technique}
---
Split a run's cost change into unit price, such as cost per turn or token, and workload, via cost per unit of work, checking whether unit prices stayed flat. A remaining gap may still have several causes.

## Sources
- sources/repos/fullsend-ai__agent-eval-harness.md: skills/eval-run/prompts/analyze-results.md

## History
- 2026-11-17 b126: created from the agent-eval-harness repo study
- 2026-11-27 evaluation closeout: statement revised per evaluation/7 (sources/owner/2026-11-27-walkthrough-evaluation-7-attribution-and-cost.md; review/evaluation-7-idea-rewordings-2026-11-27.md); Atlas recording at the evaluation theme closeout.
