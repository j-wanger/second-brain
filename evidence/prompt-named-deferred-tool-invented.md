---
name: Invented tool calls came from the harness's own prompt
kind: finding
attached_to:
  - {to: tool-interface-is-context, as: evidence+}
---
One model invented a tool in 5 of 205 calls on one harness and 0 of 185 on another; all five were a deferred tool that harness's own system prompt told it to call directly.

## Sources
- sources/repos/garrytan__g-harness-evals.md: docs/tool-discipline; 132 trials, calls cluster in 2 tasks, 16 results unknown so the count is a lower bound

## History
- 2026-11-17 b126: created from the g-harness-evals repo study
