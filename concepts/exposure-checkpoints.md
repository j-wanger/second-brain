---
name: Ask the same task before, right after, and long after the evidence
aliases: [checkpoint types, exposure-time probe, dilution test]
kind: process
parent: ablation-ladder
io: {input: "a task and the history it depends on", operation: "ask it before the relevant evidence appears, right after it, and after unrelated history piles up", output: "whether a failure comes from missing, wrong or diluted knowledge"}
hubs:
  - {hub: agent-evaluation, edge: used_for, part: "telling a wrong context element from a buried one", conditions: "needs tasks whose evidence has a known position in the history", evidence: "PERMA: scores fall from the right-after to the at-end checkpoint; 10 users, generated dialogue", cost: "one extra run per checkpoint"}
relations:
  - {to: entry-propagation-recovery, type: overlaps, why: "shared: varying when content is given to diagnose a failure; differs: this varies the gap after the evidence, that one the injection step within one run"}
  - {to: long-context-degrades, type: supports, why: "the late checkpoint measures dilution directly"}
  - {to: distractor-probe, type: overlaps, why: "shared: unrelated material is added and the damage measured; differs: this varies how much piles up over time and adds a before-evidence control"}
---
The ingredient is time: ask the same task before its evidence appears, right after, and after unrelated history piles up. This separates knowledge that is missing from knowledge that is wrong or buried.

## Implementations
- notes/items/arxiv-org-abs-2603-23231.md: PERMA asks each task at three checkpoints (zero-memory control, right after the relevant sessions, at the end) and at 10% to 100% of history length

## History
- 2026-11-15 b2: created from PERMA as a child of ablation-ladder
- 2026-11-15 b3: overlap added to entry-propagation-recovery (Compliance Trap)
