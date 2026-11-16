---
name: Warn the agent before its context fills
aliases: [memory-pressure alert]
kind: pattern
parent: persist-state-before-context-loss
hubs:
  - {hub: context-window-limits, edge: used_for, part: "saving state before eviction", conditions: "only matters if runs actually reach the threshold", evidence: "MemGPT design (warning at ~70%); not ablated alone", cost: "one token-counting hook and one message"}
relations:
  - {to: capture-now-organize-later, type: contrasts, why: "forces capture at a threshold rather than deferring organization"}
---
The trigger is a context-use threshold: when it is passed, the system warns the agent, which then writes down what it must keep.

## Implementations
- notes/items/arxiv-org-abs-2310-08560.md: MemGPT inserts a memory-pressure warning at ~70% of the window, flushes at 100%

## History
- 2026-11-15 b1: created from MemGPT
- 2026-11-15 b2: relation added to checkpoint-at-milestones (partial overlap)
- 2026-11-15 s1: placed under new parent persist-state-before-context-loss; overlap with checkpoint-at-milestones dropped; project content moved to consumption layer
