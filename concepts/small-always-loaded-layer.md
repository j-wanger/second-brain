---
name: Keep the always-loaded layer small
aliases: [paging on request, index-first memory]
kind: principle
parent: keep-loaded-context-small
hubs:
  - {hub: agent-memory, edge: used_for, part: "what goes in always-loaded context", conditions: null, evidence: article, cost: null}
  - {hub: context-window-limits, edge: used_for, part: "what sits in the prompt vs behind a lookup", conditions: "on-request lookup needs a model good at tool calls and a reason to ask; weak models stop paging early, and AWM agents called workflow tools in only 18.5% of tasks", evidence: "MemGPT deep retrieval 32% to 92% (GPT-4, chat tasks)", cost: "lookup calls; model-skill confound"}
relations:
  - {to: deterministic-memory-validator, type: supports, why: "the budget is enforced by code"}
  - {to: memory-timing-schedule, type: overlaps, why: "shared: preload vs fetch on request; differs: that one is the whole schedule axis, including never and on a trigger"}
---
Across sessions, the always-loaded layer holds an index and pointers, not content; the rest is fetched on request.

## Implementations
- Article: always-loaded memory costs tokens each session; errors spread
- notes/items/arxiv-org-abs-2310-08560.md: MemGPT keeps external stores reachable only by search; letta-code requires a root MEMORY.md index with char budgets
- notes/items/arxiv-org-abs-2409-07429.md: bound: AWM workflows exposed as callable actions were rarely used and success fell (3.6 vs 4.8) vs prompt-at-start
- notes/items/arxiv-org-abs-2508-00031.md: GCC shows only the latest commit (K=1) and serves finer slices on request; it forces a read on resume and before merge
- bound: notes/items/arxiv-org-abs-2604-04759.md: OpenClaw agents left an installed safety skill unused despite a matching description

## History
- 2026-11-15 seed: created from the worked example in FRAMEWORK.md section 8
- 2026-11-15 b1: refined from MemGPT; added "fetched on request", since MemGPT shows the other half of the idea (lookup instead of preload) and its limit (weak models stop looking)
- 2026-11-15 b1: bounded by AWM; statement unchanged, conditions now say on-request fails when the agent does not know it should ask
- 2026-11-15 b2: refined with GCC; statement unchanged; forcing the read at fixed points (resume, merge) is one answer to agents not knowing when to ask
- 2026-11-15 b2: bounded with OpenClaw; on-request content unused again
- 2026-11-15 s1: placed under new parent keep-loaded-context-small, which takes the cost and error-spread sentence; overlap with bounded-recent-memory dropped (shared part is the parent); project content moved to consumption layer
