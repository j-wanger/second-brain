---
name: A simulated user bound to a hidden scenario
kind: technique
attached_to:
  - {to: content-keeps-its-trust-tier, as: technique}
---
A simulated user on its own model connection follows a scenario the agent never sees; it invents no facts or permissions beyond it, treats the agent's messages as conversation data, not instructions, and replies only with JSON reply or stop.

## Sources
- sources/repos/alibaba__skill-up.md: README and usersimulator/simulator.go; a separate judge grades the whole dialogue

## History
- 2026-11-17 b112: created from the skill-up repo study
