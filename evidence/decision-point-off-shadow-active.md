---
name: Each model decision point runs off, shadow or active
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Give each point where a model judge decides three modes: off, shadow (asked and logged while the host's fallback acts) and active. Promote a point to active only on numbers from real sessions.

## Sources
- notes/items/gh-qybaihe-mu.md: decision modes in src/decision.ts and docs/architecture.md; unmeasured per point
- sources/repos/nirecom__agents.md: docs/architecture/jev.md; a shadow period logged classifier-judge agreement before adoption, and shadow mode stays as a per-point rollback
- sources/repos/qybaihe__mu.md: packages/kyrn-judge/src/decision.ts; new decision points start in shadow until their verdicts are compared with outcomes; kyrn/docs/04-injection-points.md: shadow verdicts are recorded in the background and never hold the turn

## History
- 2026-11-16 b38: created from mu
- 2026-11-18 b144: Sources line from the nirecom/agents repo
- 2026-11-18 b151: Sources line from the mu repo study; statement unchanged
