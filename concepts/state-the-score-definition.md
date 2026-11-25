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
Before reporting or comparing a score, write down its definition: what is counted, the counting unit, the denominator, the match rule and the scoring tool and version. Numbers computed under different definitions are not comparable.

## Implementations
- notes/items/gh-boyter-scc.md: a reported lines-removed measure had two written definitions in force and no script computing it; the recommended fix is one pinned definition
- notes/items/arxiv-org-abs-2603-24755.md: the benchmark pins its metric tool's version because rule-set changes make its verbosity score incomparable across runs
- sources/runs/exp-navigation.md: a count of pointers opened, 97% of them from one role's boilerplate, was cited to cut another role's delivery path after it had been rated as not measuring that path (the case to avoid)

## History
- 2026-11-19 b169: created by the catch-all consolidation of check-the-scoring-instrument (review/consolidate/check-the-scoring-instrument.json): a definition chosen differently, not code failing silently, moves these numbers; admission rechecked
- 2026-11-23 b177: token-and-dollar-memory-cost-disagreed (evidence+) attached from DreamBench-SWE; statement unchanged
