---
name: Rewrite a long-running agent's scratchpad rather than append to it
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
Keep a long-running agent's working scratchpad fresh: rewrite it rather than append, auto-summarize at the context limit, and add alignment reminders to prompts.

## Sources
- notes/items/cursor-com-blog-self-driving-codebases.md: "Ensuring freshness"; unmeasured
- notes/items/cursor-com-blog-scaling-agents.md: scratchpad.md is rewritten, not appended; periodic fresh starts are still needed against drift (unmeasured)

## History
- 2026-11-16 b34: created from the self-driving codebases post
- 2026-11-16 b43: Sources line from Cursor's scaling-agents post; statement unchanged
