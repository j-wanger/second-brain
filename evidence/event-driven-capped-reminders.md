---
name: Event-driven reminders at the moment, each capped
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
After a tool result, detectors (failed tool not retried, completion with open todos, empty completion) append a short reminder at maximum recency. Each has a firing cap; once a capped nudge is ignored, accept the agent's choice.

## Sources
- notes/items/arxiv-org-abs-2603-05344.md: OpenDev's eight detectors, Appendix F (todo nudges at most 2, error nudges at most 3); motivated by a claimed instruction fade past 15 tool calls, no count given; unmeasured
- notes/items/nullprogram-com-blog-2026-10-31.md: Prospero injects nudges by kind (continue, empty, loop, stop, todo), capped at 2 or 3; a successful tool call resets the counts and passing a cap ends the turn; the stop kind catches a final reply announcing work never done; unmeasured
- sources/repos/Intelligent-CAT-Lab__Agent-Planner.md: LivePlan repo reports each skipped-phase violation once and, after 5 repeats of one loop warning, escalates once to 'stop or submit'; counts survive rollback of blocked actions; unmeasured
- sources/repos/china-qijizhifeng__agentic-harness-engineering.md: execution_risk_hints.py

## History
- 2026-11-16 b17: created from OpenDev
- 2026-11-16 b24: gained a Sources line from Prospero
- 2026-11-17 b96: Sources line from the LivePlan repo
- 2026-11-17 b113: Sources line from the claude-quickstarts repository; statement unchanged
- 2026-11-17 b118: Sources line from the AHE repo study; statement unchanged
- 2026-11-17 f-b113: claude-quickstarts Sources line removed (verifier b113, log 16005): the batch-tool nudge has no firing cap; moved to enforce-advice-at-action-points as an Implementations line
- 2026-11-17 m-b115: merge repair: the claude-quickstarts Sources line f-b113 removed, restored by the union merge, removed again
