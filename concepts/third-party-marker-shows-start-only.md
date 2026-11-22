---
name: A marker another party sets shows its work started, not that it still runs
aliases: [liveness marker, reaction as progress signal, engine reports, agent judges]
kind: principle
parent: null
theme: harness-engineering
hubs:
  - {hub: stale-or-conflicting-facts, role: primary}
relations:
  - {to: judge-liveness-by-process-identity, type: overlaps, why: "shared: a leftover signal is read as proof something still runs; differs: that one is a reused pid, this one a marker its setter never has to clear"}
---
A marker another party sets, such as a reaction on a pull request, shows its work started, never that it is still running, since nothing obliges it to clear the marker. Code reports such observations; the agent judges completion.

## Implementations
- sources/repos/EveryInc__compound-engineering-plugin.md: a watch engine stopped concluding that a third-party review had finished; it reports what is observable and cheap to establish and leaves the agent to decide what those observations mean (unmeasured)
- notes/items/anthropic-com-engineering-building-c-compiler.md: parallel agents claim tasks by committing lock files with no owner or lease; thirteen remained at the final commit, some probably abandoned (inferred), so a claim shows work began, not that it continues (unmeasured)

## History
- 2026-11-17 b93: created from the compound-engineering plugin repo study; partial with judge-liveness-by-process-identity
- 2026-11-22 b176: second independent source notes/items/anthropic-com-engineering-building-c-compiler.md (second-source pass; both verifiers accepted)
