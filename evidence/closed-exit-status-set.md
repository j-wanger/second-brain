---
name: Route every stop reason through one handler with a closed status set
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Raise every stop reason (submitted, limits exceeded, time exceeded, format error, interruption) as one exception family handled in one place, so each run ends with one of a fixed set of exit statuses that code can count.

## Sources
- notes/items/gh-swe-agent-mini-swe-agent.md: mini-swe-agent's exceptions.py (InterruptAgentFlow); unmeasured

## History
- 2026-11-16 b23: created from mini-swe-agent
