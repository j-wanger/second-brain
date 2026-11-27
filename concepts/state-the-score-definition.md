---
name: Write down a score's definition before reporting or comparing it
aliases: [metric definition, pinned scorer]
kind: principle
parent: check-the-scoring-instrument
theme: evaluation
hubs:
  - {hub: misleading-scores, role: primary}
relations: []
---
Before reporting or comparing a score, state what is counted, the unit, denominator, match rule and tool or rubric version, and how partial, skipped, failed and missing results count. Reconcile changed definitions or limit comparisons.

## Implementations
- notes/items/gh-boyter-scc.md: a reported lines-removed measure had two written definitions in force and no script computing it; the recommended fix is one pinned definition
- notes/items/arxiv-org-abs-2603-24755.md: the benchmark pins its metric tool's version because rule-set changes make its verbosity score incomparable across runs

## History
- 2026-11-19 b169: created by the catch-all consolidation of check-the-scoring-instrument (review/consolidate/check-the-scoring-instrument.json): a definition chosen differently, not code failing silently, moves these numbers; admission rechecked
- 2026-11-23 b177: token-and-dollar-memory-cost-disagreed (evidence+) attached from DreamBench-SWE; statement unchanged
- 2026-11-25 f-b190: verifier b190 (log 23635): removed the exp-navigation case-to-avoid line, which matched this idea by topic, not its claim (no two numbers were compared); held as a store gap
- 2026-11-27 evaluation closeout: statement revised per evaluation/3 (sources/owner/2026-11-27-walkthrough-evaluation-3-measurement-and-reporting.md; review/evaluation-3-idea-rewordings-2026-11-27.md); Atlas recording at the evaluation theme closeout.
