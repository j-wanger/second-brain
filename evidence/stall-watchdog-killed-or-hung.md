---
name: A stall watchdog without recovery killed live work; no cap let calls hang
kind: finding
attached_to:
  - {to: spend-before-the-run, as: evidence+}
  - {to: limits-outside-the-agent, as: evidence+}
---
Of 10 concurrent background agents, six died in one short window on a 600 s stall watchdog while one finished, and all six were re-run from scratch. Where no stall cap applied, a stalled call hung 15 to 50 minutes.

## Sources
- notes/items/gh-anthropics-claude-code-issues-75036.md: reporters' observations on a closed-source agent CLI, unverified; issues 75036 and 68842

## History
- 2026-11-16 b20: created from the agent stall-watchdog issue
