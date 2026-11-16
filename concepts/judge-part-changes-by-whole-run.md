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

## History
- 2026-11-16 b31: created from Entire's agentic-search post; no idea covered measuring a part's share of the run before crediting a change to it
- 2026-11-16 b35: fine-selection-slower-than-run-all (evidence+) attached from the Ekstazi paper; statement unchanged
- 2026-11-16 b40: selected-job-slower-than-sharded-full (evidence+) attached from Google's speculative testing paper; statement unchanged
- 2026-11-16 b40: queue-arrival-vs-service-rate (technique) attached from Tian Pan's merge-queue post; statement unchanged
