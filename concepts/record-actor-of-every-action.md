---
name: Record who acted on shared state before any policy needs it
aliases: [actor kind field, attribution field first]
kind: principle
parent: null
hubs:
  - {hub: agent-changes-what-steers-it, role: primary}
  - {hub: work-split-across-agents, role: also}
relations:
  - {to: write-provenance-gate, type: overlaps, why: "shared: each change carries where it came from; differs: that one tags and gates memory writes, this one records the actor kind of every action on shared state before any policy reads it"}
---
When people and agents act on shared state, record the actor kind (person, agent, interface) on every action from the start, before any policy reads it, so attribution rules can be added later without changing the record.

## Implementations
- sources/repos/modem-dev__hunk.md: with a terminal, a browser and agents attached to one review, whose selection it is and who wrote a note need an answer, so the field ships before any policy reads it (design rationale, unmeasured)
- sources/repos/pnpm__pnpm.md: every agent-written comment, issue and pull request carries a footer naming the agent and the model used (unmeasured)

## History
- 2026-11-18 f-b142: created from the hunk repo study (verifier b142, log 19320): the b142 resolver's store_gap said write-provenance-gate covers memory entries and no idea states recording the actor of every action on shared state, so the outcome is new; actor-kind-on-every-action (technique) moved here from write-provenance-gate
- 2026-11-18 b149: refined with the pnpm repo study; statement unchanged

## History
- 2026-11-18 f-b142: created from the hunk repo study (verifier b142, log 19320): the b142 resolver's store_gap said write-provenance-gate covers memory entries and no idea states recording the actor of every action on shared state, so the outcome is new; actor-kind-on-every-action (technique) moved here from write-provenance-gate
- 2026-11-18 f-fix-b143: sources/repos/modem-dev__hunk.md line removed (verifier fix-b143, log 19715): the quoted rationale is inside note item 9, already stored as the technique actor-kind-on-every-action; one item may not be both
