---
name: Workers hand off done, concerns, deviations and findings to the asking planner
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
A root planner owns the goal and writes no code; workers run one task each in their own repo copy and write one handoff (done, concerns, deviations, findings), which the system delivers to the planner that asked.

## Sources
- notes/items/cursor-com-blog-self-driving-codebases.md: "The final system design"; unmeasured

## History
- 2026-11-16 b34: created from the self-driving codebases post
