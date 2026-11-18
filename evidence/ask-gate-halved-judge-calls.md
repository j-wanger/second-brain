---
name: A code gate halved judge calls and kept most outcome-changing asks
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
A code gate before an action judge cut requests from 28,036 to 14,326 (-48.9%) and estimated input tokens from 64.2M to 20.5M (-68.1%), still asking 327 of 338 (96.7%) calls whose verdict changed what the agent saw.

## Sources
- sources/repos/DevMortimer__pi-warden.md: one machine, six days; recall against verdicts from earlier releases; 16 of 338 rows resolved only to a command preview

## History
- 2026-11-17 b91: created from the pi-warden repository
