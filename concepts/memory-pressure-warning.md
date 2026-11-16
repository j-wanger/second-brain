---
name: Warn the agent before its context fills
aliases: [memory-pressure alert]
kind: pattern
state: proposed
hubs:
  - {hub: context-window-limits, edge: used_for, part: "saving state before eviction", conditions: "only matters if runs actually reach the threshold", evidence: "MemGPT design (warning at ~70%); not ablated alone", cost: "one token-counting hook and one message"}
  - {hub: na-na, edge: applies_to, part: "builder gene: notice at threshold to write plan and open findings to a file", conditions: "check run logs first for window hits", evidence: "proposed", cost: "about half a day"}
relations:
  - {to: capture-now-organize-later, type: contrasts, why: "forces capture at a threshold rather than deferring organization"}
  - {to: checkpoint-at-milestones, type: overlaps, why: "shared: the agent writes state to disk before losing context; differs: this one is triggered by a context threshold, that one by the agent at milestones"}
---
When context use passes a threshold, tell the agent so it can write down what it must keep before old context is dropped.

## Implementations
- notes/items/arxiv-org-abs-2310-08560.md: MemGPT inserts a memory-pressure warning at ~70% of the window, flushes at 100%

## History
- 2026-11-15 b1: created from MemGPT
- 2026-11-15 b2: relation added to checkpoint-at-milestones (partial overlap)
