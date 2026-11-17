---
name: Derive what an agent read from its tool-call log, not its own report
kind: technique
attached_to:
  - {to: separate-retrieval-from-use, as: technique}
---
Turn each logged read call (path, offset, limit) into per-file line intervals to get the agent's read set. Asking the agent to tag what it read changes the context being measured and adds a task it can fail.

## Sources
- notes/items/arxiv-org-abs-2602-05892.md: the note's proposal against ContextBench's explore_context tag protocol; whether logs carry enough detail is unchecked

## History
- 2026-11-17 b80: created from ContextBench
