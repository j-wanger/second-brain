---
name: Share cross-session memory as widely as users expect it to carry
aliases: [memory scope, shared memory across threads]
kind: principle
parent: null
hubs:
  - {hub: memory-recall-misses, role: primary}
relations: []
---
Decide how widely cross-session memory is shared by where users expect it to carry, such as across every chat thread on a platform, while each session keeps its own isolated workspace.

## Implementations
- sources/repos/cyrusagents__cyrus.md: one auto-memory folder per chat platform, shared by every thread; the first design kept memory per thread and was reworked on user feedback (unmeasured)

## History
- 2026-11-17 f-b121: created from the Cyrus repo study (verifier b121, log 16859: no idea stated how widely memory should be shared, so the outcome is new, not a technique of memory-can-raise-task-outcomes); the technique shared-memory-per-platform is folded in
