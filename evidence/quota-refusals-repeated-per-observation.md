---
name: Without a breaker, capped users re-bought the same quota refusal
kind: finding
attached_to:
  - {to: retry-only-on-the-cause, as: evidence+}
---
Before a persisted quota breaker, a background memory agent sent one more request per observation after hitting a provider cap; 11 capped users produced tens of thousands of cap events in one day, roughly a hundred per successful observation.

## Sources
- sources/repos/thedotmack__claude-mem.md: src/shared/quota-cooldown.ts code comment; production observation, no method stated

## History
- 2026-11-18 b159: created from the claude-mem repo study
