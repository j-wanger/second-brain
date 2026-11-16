---
name: Check each fact stays stored for as long as it is needed
aliases: [memory retention rate, required lifespan]
kind: process
parent: planted-ground-truth
io: {input: "planted facts, each with a required lifespan (first mention until update, project end or timeline end)", operation: "at checkpoints inside the lifespan, test whether the fact is still in the store", output: "retention rate per fact"}
hubs:
  - {hub: agent-memory, edge: used_for, part: "auditing what a bounded store evicts too early", conditions: "check presence by ID or string; a judge over top-k similar entries counts retrieval misses as forgetting", evidence: "PerMemBench retention rate, 20 checkpoints per fact", cost: "one presence check per checkpoint"}
  - {hub: agent-evaluation, edge: used_for, part: "scoring the store directly rather than through answers", conditions: null, evidence: "same", cost: null}
relations:
  - {to: stale-use-probe, type: overlaps, why: "shared: each planted fact has a lifespan; differs: this checks presence during it, that one checks absence of use after it"}
---
The planted facts each have a span in which they are needed. Check the store itself at points inside that span: a fact evicted before its span ends is a failure even if no question hit it.

## Implementations
- notes/items/arxiv-org-abs-2605-25535.md: PerMemBench Memory Retention Rate samples 20 checkpoints per fact; presence is judged by an LLM over the top-10 similar entries

## History
- 2026-11-15 b3: created from PerMemBench as a child of planted-ground-truth
