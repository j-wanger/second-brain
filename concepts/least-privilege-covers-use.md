---
name: Least privilege covers which tool is used, not only what is granted
aliases: [least privilege of use]
kind: principle
parent: null
hubs:
  - {hub: agent-oversteps-its-limits, role: primary}
relations:
  - {to: authorize-tool-calls-as-a-set, type: supports, why: "both move authorization from the grant to the moment of use"}
---
Least privilege applies to use as well as possession: an agent holding an acceptable grant may still choose an unnecessarily powerful tool it has available.

## Implementations
- sources/repos/narumiruna__pi-extensions.md: a least-privilege research note in the repo states it as a synthesis of the literature it reviews (unmeasured)

## History
- 2026-11-18 b143: created from the pi-extensions repo study; no idea covered privilege at the moment of use, separate from what was granted
