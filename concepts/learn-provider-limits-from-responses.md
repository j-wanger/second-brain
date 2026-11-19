---
name: Learn a model route's real limits from what it accepts and refuses
aliases: [observed context window, learned provider limit]
kind: principle
parent: null
theme: harness-engineering
hubs:
  - {hub: context-budget, role: primary}
relations:
  - {to: check-a-setting-by-its-effect, type: overlaps, why: "shared: a declared value is checked against observed behaviour; differs: here the value is a provider's limit, learned continually from accepted and refused requests rather than tested once"}
---
A model route's declared limits may not be what it actually accepts. Plan against limits learned from its responses: an accepted request only raises a lower bound, and a refusal that states a number caps the limit until newer evidence.

## Implementations
- sources/repos/razzant__ouroboros.md: a long-lived agent runtime plans each route's usable input from durable acceptance and refusal evidence, never from an acceptance alone as proof of room for a reply (unmeasured)

## History
- 2026-11-18 f-b151: created from the Ouroboros repo study (verifier b151, log 20214): the b151 resolver's store_gap said no idea covers learning a provider limit from observed acceptances and refusals, so the outcome is new; learn-window-from-acceptances-and-refusals (technique) moved here from check-a-setting-by-its-effect
