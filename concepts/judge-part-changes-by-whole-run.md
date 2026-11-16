---
name: Judge a change to one part by the whole run
aliases: [measure the share first, tool speed-up vs wall clock]
kind: principle
parent: null
hubs:
  - {hub: unattributed-results, role: primary}
relations:
  - {to: cost-beside-accuracy, type: supports, why: both judge a change by what the whole run costs, not only the part it targets}
---
Judge a change to one part of an agent run, such as a tool, by the whole run's time, calls and cost, after measuring that part's share. A big gain in a small share, or one offset elsewhere, moves little.

## Implementations
- notes/items/entire-com-blog-improving-agentic-search-in-coding-agents.md: before crediting a tool change with a time saving, split agent time into model time and tool time from the run journals (the note's advice, unmeasured)
- notes/items/arxiv-org-abs-2601-00753.md: a hard size cap forces work splits that each pay fixed CI overhead, so median time per unit can fall while total time rises (the note's inference)

## History
- 2026-11-16 b31: created from Entire's agentic-search post; no idea covered measuring a part's share of the run before crediting a change to it
- 2026-11-16 b35: fine-selection-slower-than-run-all (evidence+) attached from the Ekstazi paper; statement unchanged
- 2026-11-16 b41: refined with the agent PR review-effort paper; statement unchanged
