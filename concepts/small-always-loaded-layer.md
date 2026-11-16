---
name: Keep the always-loaded layer small
aliases: [paging on request, index-first memory]
kind: principle
state: proposed
hubs:
  - {hub: agent-memory, edge: used_for, part: "what goes in always-loaded context", conditions: null, evidence: article, cost: null}
  - {hub: context-window-limits, edge: used_for, part: "what sits in the prompt vs behind a lookup", conditions: "on-request lookup needs a model good at tool calls and a reason to ask; weak models stop paging early, and AWM agents called workflow tools in only 18.5% of tasks", evidence: "MemGPT deep retrieval 32% to 92% (GPT-4, chat tasks)", cost: "lookup calls; model-skill confound"}
  - {hub: nanaclaw, edge: applies_to, part: "always-loaded slot", conditions: null, evidence: article, cost: null}
  - {hub: na-na, edge: applies_to, part: "gene: expose intent or past findings via lookup tool vs at start", conditions: null, evidence: "proposed, unmeasured", cost: null}
relations:
  - {to: bounded-recent-memory, type: overlaps, why: "shared: what is loaded every turn stays small because of context cost; differs: that one keeps recent content, this one an index of pointers"}
  - {to: deterministic-memory-validator, type: supports, why: "the budget is enforced by code"}
  - {to: memory-timing-schedule, type: overlaps, why: "shared: preload vs fetch on request; differs: that one is the whole schedule axis, including never and on a trigger"}
---
The layer loaded into every session holds an index and pointers, not content; the rest is fetched on request. It costs tokens every time and spreads its errors everywhere.

## Implementations
- Article: always-loaded memory costs tokens each session; errors spread
- nanaclaw: always-loaded slot
- nana-pi: start-file budget
- notes/items/arxiv-org-abs-2310-08560.md: MemGPT keeps external stores reachable only by search; letta-code requires a root MEMORY.md index with char budgets
- notes/items/arxiv-org-abs-2409-07429.md: bound: AWM workflows exposed as callable actions were rarely used and success fell (3.6 vs 4.8) vs prompt-at-start
- notes/items/arxiv-org-abs-2508-00031.md: GCC shows only the latest commit (K=1) and serves finer slices on request; it forces a read on resume and before merge

## History
- 2026-11-15 seed: created from the worked example in FRAMEWORK.md section 8
- 2026-11-15 b1: refined from MemGPT; added "fetched on request", since MemGPT shows the other half of the idea (lookup instead of preload) and its limit (weak models stop looking)
- 2026-11-15 b1: bounded by AWM; statement unchanged, conditions now say on-request fails when the agent does not know it should ask
- 2026-11-15 b2: refined with GCC; statement unchanged; forcing the read at fixed points (resume, merge) is one answer to agents not knowing when to ask
