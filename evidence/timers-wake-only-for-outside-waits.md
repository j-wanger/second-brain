---
name: Timers wake an agent only for outside waits
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Let timers wake an agent to check on outside-world waits, but never to re-run a verdict loop or duplicate a poller that already exists.

## Sources
- notes/items/gh-wanshuiyin-auto-claude-code-research-in-sleep.md: external-cadence.md; unmeasured

## History
- 2026-11-16 b47: created from the ARIS auto-research study
