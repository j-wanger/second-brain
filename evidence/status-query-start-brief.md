---
name: Build the start brief from status queries, not similarity
kind: technique
attached_to:
  - {to: small-always-loaded-layer, as: technique}
---
At session start, run bounded status queries (active tasks, open decisions, recent checkpoints within a per-harness window) instead of a similarity search, and cap the brief at 10,000 characters.

## Sources
- notes/items/gh-basicmachines-co-basic-memory.md: Basic Memory SessionStart hook over note frontmatter (unmeasured)
- sources/repos/basicmachines-co__basic-memory.md: hook.py gathers active-task, open-decision and session-checkpoint queries in parallel; MAX_BRIEF_CHARS = 10_000 (unmeasured)

## History
- 2026-11-16 b31: created from Basic Memory
- 2026-11-17 b116: Sources line from the Basic Memory repo note; statement unchanged
