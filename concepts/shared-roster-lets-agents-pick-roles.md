---
name: A shared roster lets parallel agents pick complementary roles
aliases: [self-owned role file, role roster without assignment]
kind: pattern
parent: null
theme: harness-engineering
hubs:
  - {hub: work-split-across-agents, role: primary}
relations:
  - {to: shared-work-view-carries-coordination, type: overlaps, why: "shared: a record every agent reads carries the coordination; differs: that one is a view of each other's actual work, this one a roster of the roles each has taken"}
  - {to: same-model-swarms-fail-together, type: contrasts, why: "there prompted roles change correlated failure little; here agents choose complementary roles themselves from a shared record (unmeasured)"}
---
Parallel agents can specialize without anyone assigning roles: each keeps its own role file, rewritten only when its work really shifts, and every agent reads a consolidated roster of all roles before planning.

## Implementations
- sources/repos/proteus-evolve__Proteus.md: CORAL-style research workers keep a self-owned public role file citing real artifacts; a periodic consolidation audits role, lane and posture coverage into a roster all read at planning time (unmeasured)

## History
- 2026-11-18 f-b150: created (verifier b150, log 20012): b150's store_gap said no idea covers role specialization, which makes the outcome new; the Proteus line moved here from same-model-swarms-fail-together, whose correlated-failure claim it does not instance
