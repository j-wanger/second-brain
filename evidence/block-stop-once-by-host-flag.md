---
name: Pass every stop check once the host marks a repeat stop
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Every stop check returns pass when the host's stop-hook-active flag is set, so a stop block fires once and the agent's second stop goes through.

## Sources
- notes/items/gh-carlrannaberg-claudekit.md: base hook class in one toolkit; read, not run

## History
- 2026-11-16 b14: created from claudekit
