---
name: Read a marker by its verified meaning and freshness
aliases: [liveness marker, reaction as progress signal, engine reports, agent judges]
kind: principle
parent: null
theme: harness-engineering
hubs:
  - {hub: stale-or-conflicting-facts, role: primary}
relations:
  - {to: judge-liveness-by-process-identity, type: overlaps, why: "shared: a leftover signal is read as proof something still runs; differs: that one is a reused pid, this one a marker its setter never has to clear"}
---
A marker another party sets, such as a pull-request reaction, shows only what its verified meaning, source and freshness support; an old started marker proves neither current activity nor completion. Code or model judgment assesses completion under agreed checks.

## Implementations
- sources/repos/EveryInc__compound-engineering-plugin.md: a watch engine stopped concluding that a third-party review had finished; it reports what is observable and cheap to establish and leaves the agent to decide what those observations mean (unmeasured)
- notes/items/anthropic-com-engineering-building-c-compiler.md: parallel agents claim tasks by committing lock files with no owner or lease; thirteen remained at the final commit, some probably abandoned (inferred), so a claim shows work began, not that it continues (unmeasured)

## History
- 2026-11-17 b93: created from the compound-engineering plugin repo study; partial with judge-liveness-by-process-identity
- 2026-11-22 b176: second independent source notes/items/anthropic-com-engineering-building-c-compiler.md (second-source pass; both verifiers accepted)
- 2026-11-26 harness-engineering closeout: statement and name replaced per the owner's walkthrough answer on harness-engineering/10 (sources/owner/2026-11-26-walkthrough-harness-engineering-10-supervision-and-effects.md); reviewer-accepted wording (review/harness-engineering-10-idea-rewordings-2026-11-26.md); unsigned, so a direct edit
