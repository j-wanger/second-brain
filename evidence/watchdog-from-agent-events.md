---
name: Judge a stalled agent from its own events, not CPU
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
The watchdog reads the agent's events: tool start and end events track tools in flight, streamed text resets an idle clock, tool and idle timeouts are separate, and a watchdog stop records its own reason.

## Sources
- notes/items/gh-alexparamonov-pi-subagents-lite.md: pure watchdog with an injected clock; both timeouts 45 minutes, chosen, not measured
- sources/repos/AlexParamonov__pi-subagents-lite.md: second note on the same repo: tool and idle clocks both default to 45 minutes, and a kill notifies the parent session

## History
- 2026-11-16 b36: created from pi-subagents-lite
- 2026-11-17 b87: refined with a second pi-subagents-lite note; statement unchanged
