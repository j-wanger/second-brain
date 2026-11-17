---
name: A long-lived agent stops when its own instructions are superseded
aliases: []
kind: pattern
parent: null
hubs:
  - {hub: stale-or-conflicting-facts, role: primary}
relations:
  - {to: drop-stale-before-exposure, type: borrows_from, why: "retire what is superseded before it acts; here the stale item is the agent's own instructions, not a stored fact"}
---
A long-lived agent checks at each cycle start whether the instructions it runs have been superseded; if a newer version is published, it stops without acting, so it can be relaunched on the current one.

## Implementations
- sources/repos/NVIDIA__OpenShell.md: a long-lived watcher reads the published payload version at each cycle start and, if newer than its own, stops without writing so the operator relaunches it (unmeasured)

## History
- 2026-11-17 f-b100: created (verifier b100, log 14444): no idea covered an agent checking that its own instructions are current, so new rather than an instance of drop-stale-before-exposure
