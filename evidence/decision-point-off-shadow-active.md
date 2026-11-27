---
name: "One design runs each model decision point off, shadow or active"
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
  - {to: stage-harness-change-live, as: technique}
---
One design gives each point where a model judge decides three modes: off, shadow (asked and logged while the host's fallback acts) and active, promoting a point to active on numbers from real sessions.

## Sources
- notes/items/gh-qybaihe-mu.md: decision modes in src/decision.ts and docs/architecture.md; unmeasured per point
- sources/repos/nirecom__agents.md: docs/architecture/jev.md; a shadow period logged classifier-judge agreement before adoption, and shadow mode stays as a per-point rollback

## History
- 2026-11-16 b38: created from mu
- 2026-11-18 b144: Sources line from the nirecom/agents repo
- 2026-11-18 b151: Sources line from the mu repo study; statement unchanged
- 2026-11-18 f-b151: verifier b151 (log 20164): the gh-qybaihe-mu note line already cites decision.ts for the modes; item 44's arrival-time technique, which the log's store_gap says no idea covers, needed its own resolution (new idea per PROCESS step 4), not folding into this item; qybaihe__mu line removed; statement unchanged
- 2026-11-19 b168: attached to stage-harness-change-live as technique (promotion pass): shadow per decision point, promoted on real-session numbers, shadow kept as rollback
- 2026-11-23 b181: shadow-judge-got-no-real-candidates attached as evidence- from the mu repo study; statement unchanged
- 2026-11-27 improving-the-harness closeout: statement and display name revised per improving-the-harness/7 (sources/owner/2026-11-27-walkthrough-improving-the-harness-7-rollout-and-recovery.md; review/improving-the-harness-7-idea-rewordings-2026-11-27.md); Atlas recording at the improving-the-harness theme closeout.
