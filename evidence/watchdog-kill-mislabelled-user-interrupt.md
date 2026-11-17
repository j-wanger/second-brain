---
name: A stall watchdog's kill was labelled a user interrupt
kind: finding
attached_to:
  - {to: retry-only-on-the-cause, as: evidence+}
---
On thaw, a 600-second stall watchdog expired retroactively and labelled its kill a user interrupt, fatal for 4 of 9 subagents in one event, so the recorded cause was wrong.

## Sources
- notes/items/gh-anthropics-claude-code-issues-92264.md: issue #92264, one reporter

## History
- 2026-11-16 b65: created from the Claude Code idle-session park issue
