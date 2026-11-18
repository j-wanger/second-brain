---
name: An engine applies a skill's directives and bounces the rest to the agent
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Mark skill install steps with machine directives a deterministic engine applies; any step it cannot do bounces to the agent, which follows the same prose, never to the human or an abort. Removal derives from the apply journal.

## Sources
- sources/repos/nanocoai__nanoclaw.md: scripts/skill-apply.ts and docs/skill-guidelines.md; unmeasured

## History
- 2026-11-18 b143: created from the nanoclaw repo study
