---
type: problem
name: context-window-limits
aliases: [long context, context overflow]
---
How an agent keeps working when its task or conversation outgrows the context window.

## Concepts
- small-always-loaded-layer: Keep the always-loaded layer small
- knowledge-moves-between-layers: Knowledge moves between layers, both ways
- memory-pressure-warning: Warn the agent before its context fills
- long-context-degrades: More context lowers accuracy
- checkpoint-at-milestones: Checkpoint progress at milestones, read it on resume
- keep-loaded-context-small: Keep what is loaded every turn small
- persist-state-before-context-loss: Save working state before context is lost
