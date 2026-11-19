---
name: A lesson's reach should match its independent cases
aliases: [evidence threshold for lessons]
kind: principle
parent: null
theme: agent-memory
hubs:
  - {hub: store-fills-with-the-wrong-things, role: primary}
relations:
  - {to: lesson-states-the-class-not-the-case, type: bounds, why: "stating the class is warranted only once independent cases show the class exists"}
  - {to: failures-correlate-across-models, type: overlaps, why: "shared: cases treated as independent often are not; differs: this is about promoting a learned lesson"}
---
Scale a lesson from runs to its independent support: one case earns a fixture or note, and only independent cases across tasks earn a shared rule. Child runs, replays and clones of one setup are repeated trials, not independent cases.

## Implementations
- sources/repos/eunomia-bpf__agentsight.md: the skill's failure taxonomy maps one case to an anecdote or regression fixture, one parent task to within-task friction, independent cases to a shared procedure, and held-out improvement to promotion (unmeasured)
- sources/repos/quqxui__RSI-Flow.md: diagnosis counts recurrence by distinct task, treats repeated runs as evidence events, and states that repeated observations do not establish a shared cause (unmeasured)

## History
- 2026-11-17 b124: created from the AgentSight repo study; no idea set an evidence threshold for promoting a lesson
- 2026-11-17 b131: mine-repeated-steering-into-rules attached from the HumanLayer monorepo study
- 2026-11-18 b141: one-session-idle-count-mispruned-tools (evidence+) attached from the TokenEconomizer repo study; statement unchanged
- 2026-11-18 b150: refined with the RSI-Flow repo study; statement unchanged
