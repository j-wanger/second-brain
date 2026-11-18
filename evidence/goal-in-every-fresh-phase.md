---
name: Give every fresh-context phase the goal
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
When each phase of an episode starts with fresh context, inject the goal text into every phase's prompt; if only the action phase sees it, earlier phases plan unrelated work and action starts without context or budget.

## Sources
- sources/repos/proteus-evolve__Proteus.md: proteus/core/episode.py; the source's design rationale, unmeasured

## History
- 2026-11-18 b150: created from the Proteus repo study
