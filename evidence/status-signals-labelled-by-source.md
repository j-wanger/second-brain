---
name: Label each agent status by where it came from
kind: technique
attached_to:
  - {to: tool-output-states-its-limits, as: technique}
---
Split an agent's status signals by source: states posted by the agent's own hooks (stopped, blocked) count as definitive, while states guessed from its output (idle, working) are marked as heuristic and liable to flap.

## Sources
- notes/items/gh-ark0n-codeman.md: session-wait-registry; documented as flapping, unmeasured

## History
- 2026-11-16 b36: created from Codeman
