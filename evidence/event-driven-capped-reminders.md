---
name: Event-driven reminders at the moment, each capped
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
After a tool result, detectors (failed tool not retried, completion with open todos, empty completion) append a short reminder at maximum recency. Each has a firing cap; once a capped nudge is ignored, accept the agent's choice.

## Sources
- notes/items/arxiv-org-abs-2603-05344.md: OpenDev's eight detectors, Appendix F (todo nudges at most 2, error nudges at most 3); motivated by a claimed instruction fade past 15 tool calls, no count given; unmeasured

## History
- 2026-11-16 b17: created from OpenDev
