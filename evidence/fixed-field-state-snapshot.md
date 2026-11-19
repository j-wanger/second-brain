---
name: Compress history into a short fixed-field state snapshot
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
Summarize the run so far into fixed labelled lines (task, location, inventory, discovered objects, key events), facts only, unknown written as unknown, at most 600 characters. With no model available, fall back to the last 3 raw steps.

## Sources
- sources/repos/ulab-uiuc__AgentDebug.md: agentdebug/memory/summarized_memory.py, for embodied tasks; read, not run

## History
- 2026-11-18 b161: created from the AgentDebug repo note
- 2026-11-19 b169: moved from keep-loaded-context-small to persist-state-before-context-loss (consolidation): writes a fixed-field state record before history is dropped
