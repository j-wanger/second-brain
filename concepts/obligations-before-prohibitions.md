---
name: Doing nothing passes every prohibition
aliases: [obligations vs negative invariants, trivial pass]
kind: principle
parent: null
hubs:
  - {hub: agent-evaluation, edge: used_for, part: "choosing the headline score", conditions: null, evidence: "AOEP-v0 pilot: a store-nothing system passes every negative invariant; headline is obligations (governed reducer 15/15, naive baselines 7/15); 15 obligations, one 7B reader", cost: "positive duties to define per test"}
relations:
  - {to: selective-repair, type: overlaps, why: "shared: a one-sided check has a trivial pass; differs: there wiping everything passes the removal check"}
  - {to: stale-use-probe, type: bounds, why: "a must-not-appear score alone rewards a system that recalls nothing"}
  - {to: no-weighted-composite-score, type: supports, why: "duties and guards are reported apart"}
---
Score what a system must do as the headline, and what it must not do as a guard. A system that does nothing, or a test that asserts nothing, passes every prohibition.

## Implementations
- notes/items/arxiv-org-abs-2606-30306.md: AOEP-v0 splits obligations (headline) from negative invariants such as no leakage, noting a store-nothing system passes the latter trivially

## History
- 2026-11-15 b3: created from the always-on agents survey
- 2026-11-15 b3: overlap added to selective-repair (MemSecBench)
