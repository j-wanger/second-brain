---
name: When a tool becomes available is a choice of its own
aliases: [tool unlock after an event, delayed tool exposure]
kind: principle
parent: memory-timing-schedule
theme: harness-engineering
hubs:
  - {hub: agent-misuses-its-tools, role: primary}
relations:
  - {to: tool-interface-is-context, type: supports, why: "what the agent can call is context, so when it appears changes behaviour as its wording does"}
---
Applied to tools: the same tool given from the first step can hurt, while given after an event, such as repeated failed attempts, it can help.

## Implementations
- notes/items/arxiv-org-abs-2503-21557.md: debug-gym unlocks a pdb tool only after the fifth code rewrite, debug(5), beside giving it from step one and not at all (3 runs per cell)
- notes/items/arxiv-org-abs-2604-03515.md: Prometheus and AutoCodeRover scope tools per phase or graph node, exposing a tool only where it applies (unmeasured)
- notes/items/arxiv-org-abs-2606-06284.md: CMTF shows a tool only when it is causally needed for the next step toward the goal, not by semantic relevance to the query
- sources/repos/ChenChiShui__selective-skill-invocation.md: case studies show a relevant skill should be skipped until its preconditions hold or when its behaviour conflicts with a user constraint; relevance alone is no trigger (unmeasured)

## History
- 2026-11-17 b74: created from debug-gym; memory-timing-schedule covers the same schedule axis for memory only, so this is a partial overlap, not a refinement
- 2026-11-17 f-b74: verifier b74 (logs 11368, 11369): made a child of memory-timing-schedule, which already holds non-memory exposure schedules; overlaps relation removed on both sides and the statement says only what it adds
- 2026-11-17 b80: refined with the scaffold taxonomy; statement unchanged
- 2026-11-17 b84: refined with the causal minimal tool filtering paper; causal-one-tool-filter-on-oracle-goal (evidence+) and expose-next-tool-on-contract-path (technique) attached; statement unchanged
- 2026-11-17 b90: refined with the Skill or Skip repo; statement unchanged
- 2026-11-17 f-b84: CMTF line removed (verifier b84, log 12792): the mechanism is already the attached technique expose-next-tool-on-contract-path; statement unchanged
