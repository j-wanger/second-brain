---
name: Charge billed calls that failed to parse against the cost limit
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Stop a run at a step limit, a cost limit or a wall-clock limit, or after 3 consecutive format errors, and add the cost of a model call whose reply failed to parse, since it was billed.

## Sources
- sources/repos/SWE-agent__mini-swe-agent.md: agents/default.py; default cost limit 3.0 (unmeasured)

## History
- 2026-11-17 b104: created from the mini-swe-agent repo study
