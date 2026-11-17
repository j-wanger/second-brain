---
name: Workers hand off done, concerns, deviations and findings to the asking planner
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
A root planner owns the goal and writes no code; workers run one task each in their own repo copy and write one handoff (done, concerns, deviations, findings), which the system delivers to the planner that asked.

## Sources
- notes/items/cursor-com-blog-self-driving-codebases.md: "The final system design"; unmeasured
- notes/items/cursor-com-blog-scaling-agents.md: the earlier post's final design: planners own a scope and spawn sub-planners recursively; a worker owns one task in its own repo copy and ends with one handoff

## History
- 2026-11-16 b34: created from the self-driving codebases post
- 2026-11-16 b43: Sources line from Cursor's scaling-agents post; statement unchanged
