---
name: Feed a transcript summariser only dialogue, tool names and the recent end
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
Before a model summarises an agent transcript, filter out system messages, thinking, tool inputs and tool results, keep user and assistant text plus tool names, and past a 50000-character budget truncate from the beginning so the most recent turns survive.

## Sources
- sources/repos/re-cinq__shift-log.md: internal/agent/summariser.go, with a truncation marker at the cut; the task's opening turns are what gets cut (read in code; unmeasured)

## History
- 2026-11-18 b152: created from the shift-log repo study
- 2026-11-19 b169: moved from keep-loaded-context-small to persist-state-before-context-loss (consolidation): prepares the transcript for the summary kept across context loss, like serialize-transcript-for-summarizer
