---
name: Many agent benchmarks had no holdout, and a top agent hardcoded one
aliases: [no-holdout benchmarks]
kind: finding
attached_to:
  - {to: holdout-matches-the-claim, as: evidence+}
---
Of 17 agent benchmarks surveyed, 7 had no holdout set. On one web benchmark, the top agent hardcoded site-specific URL policies.

## Sources
- notes/items/arxiv-org-abs-2407-01502.md: Section 5, Table 1
- sources/repos/benediktstroebl__agent-evals.md: README: the top web agent's prompt was modified per site; a tree-search agent used 6 internal tests for one model and 4 for another, learned only by correspondence

## History
- 2026-11-16 b9: created from AI Agents That Matter
- 2026-11-17 b116: Sources line from the agent-evals repo note; statement unchanged
