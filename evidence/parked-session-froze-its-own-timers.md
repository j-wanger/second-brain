---
name: A parked agent session froze its subagents and its own timers
kind: finding
attached_to:
  - {to: limits-outside-the-agent, as: evidence+}
---
In an idle background agent session, subagents stopped over 38 to 85 seconds after the main turn ended and all resumed in the same millisecond 40 to 48 minutes later, when the operator opened it; no timer fired meanwhile.

## Sources
- notes/items/gh-anthropics-claude-code-issues-92264.md: one reporter's diagnosis on issue #92264; the thaw trigger is inferred; fixed or not unverified

## History
- 2026-11-16 b65: created from the Claude Code idle-session park issue
