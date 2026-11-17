---
name: Warn the agent before its context fills
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
aliases: [memory-pressure alert]
---
The trigger is a context-use threshold: when it is passed, the system warns the agent, which then writes down what it must keep.

## Sources
- notes/items/arxiv-org-abs-2310-08560.md: MemGPT inserts a memory-pressure warning at ~70% of the window, flushes at 100%
- notes/items/gh-openclaw-openclaw.md: OpenClaw runs a silent turn before compaction asking the agent to append new facts to the daily note; replayed paragraphs rejected by an exact-text check
- notes/items/gh-garrytan-gbrain.md: gbrain adds one notice at 80% of the window to save what matters before compaction, at most once per compaction segment; unmeasured

## History
- 2026-11-15 b1: created from MemGPT
- 2026-11-15 b2: relation added to checkpoint-at-milestones (partial overlap)
- 2026-11-15 s1: placed under new parent persist-state-before-context-loss; overlap with checkpoint-at-milestones dropped; project content moved to consumption layer
- 2026-11-16 s2: moved from concepts/ to evidence/ as a technique attached to persist-state-before-context-loss (hub review v2, signed off); hub links and concept relations dropped
- 2026-11-16 b31: Sources line from OpenClaw; statement unchanged
- 2026-11-16 b60: Sources line from gbrain; statement unchanged
