---
name: Re-issue a dropped turn from a stop hook, capped and mutation-aware
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
A stop hook spots a dropped stream and re-issues the turn, caps the attempts, and tells the agent not to re-run Edit or Bash mutations that already finished.

## Sources
- notes/items/gh-anthropics-claude-code-issues-75036.md: issue 72492, the reporter's stopgap; the note's own runner refuses retries for mutating work, because a retry repeats mutations, and hands the next attempt a carry brief (unmeasured)

## History
- 2026-11-16 b20: created from the agent stall-watchdog issue
