---
name: A subagent polling to stay awake burned a fifth of one user's usage
kind: finding
attached_to:
  - {to: limits-outside-the-agent, as: evidence+}
---
Subagents that backgrounded work polled for 5.25 h across 73 loops, against 0.25 h for 333 that did not; one stuck subagent made 3,876 no-op calls, about 1.9B tokens and 21% of a user's 40-day usage.

## Sources
- notes/items/gh-anthropics-claude-code-issues-100595.md: individual commenters' reports (tapabratadey, HowIII)

## History
- 2026-11-16 b65: created from the Claude Code subagent background-stall issue
