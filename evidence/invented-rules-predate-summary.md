---
name: Invented permission rules usually began before the summary
kind: finding
attached_to:
  - {to: scope-permission-wording, as: mixed}
---
In 46 of 64 development cases, an unsupported rule in a compaction summary was already guessed in the agent's earlier reasoning (39 in its first turn); on held-out sets, 85 of 110 followed a rejected request instead.

## Sources
- sources/repos/Chuw1__handoff-audit.md: post hoc, model-reader-confirmed sources only; 61 of 64 development cases came from three report templates

## History
- 2026-11-17 b90: created from the handoff-audit repo
- 2026-11-17 f-b90: verifier b90 (log 13426): also attached as evidence- to scope-permission-wording; on held-out instances 85 of 110 followed a rejected request, not a guess seeded by vague wording
- 2026-11-18 x: attached both for and against scope-permission-wording; now one mixed attachment (owner ruling: mixed type)
