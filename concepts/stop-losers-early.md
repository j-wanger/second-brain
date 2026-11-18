---
name: When most changes do not help, testing savings come from stopping losers early
aliases: [futility stopping]
kind: tradeoff
parent: null
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: stop-repeats-on-the-decision, type: bounds, why: "a sequential rule that also stops for futility saved samples under no effect, the case where a win-only rule runs longer"}
status: dropped
demoted_to: stop-losers-early
---
When most candidate changes do not help, a sequential test saves most by stopping losers early for futility, not by declaring winners early.

## Implementations
- notes/items/arxiv-org-abs-2606-24871.md: SPRT-z stops for futility below a lower boundary as well as for a win above an upper one, set from a pre-set launch threshold and both error rates

## History
- 2026-11-17 f-b72: created (verifier b72, log 11167): the b72 store_gap said no idea covers stopping losers early, which makes the outcome new; sequential-stops-mostly-futility attached as evidence+
- 2026-11-18 c: demoted to technique stop-losers-early on stop-repeats-on-the-decision: 'Stopping losers early for futility' is a specific stop rule for 'stop on what the result is used for' when the decision is which candidate changes to keep.
