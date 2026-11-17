---
name: Have the agent rewrite its todo file so the plan sits at the end of context
kind: technique
attached_to:
  - {to: memory-timing-schedule, as: technique}
---
The agent keeps a todo.md and rewrites it as it goes, which pushes the plan to the end of the context, where the model attends most.

## Sources
- notes/items/manus-im-blog-context-engineering-for-ai-agents-lessons-from-building-manus.md: recitation; no ablation

## History
- 2026-11-16 b61: created from Manus's context-engineering post
