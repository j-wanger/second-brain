---
name: Render shared rules in a fixed order ahead of each agent's mission
kind: technique
attached_to:
  - {to: stable-prefix-for-cache, as: technique}
---
Render rules shared by many agents as one section ahead of each agent's mission, in creation order so no prompt prefix churns; it ends saying the shared rule wins, and caps of 120, 1200 and 4000 characters bound it.

## Sources
- sources/repos/enes-alatas__spool.md: FleetRulesSection in prompt.go and caps in rules.go

## History
- 2026-11-17 b123: created from the spool repo study
