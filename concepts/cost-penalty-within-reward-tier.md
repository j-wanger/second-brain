---
name: "Comparing cost among equally successful samples is one design"
aliases: [same-tier cost penalty, cost re-ranks winners only]
kind: pattern
parent: null
theme: improving-the-harness
hubs:
  - {hub: wasted-model-calls, role: primary}
relations:
  - {to: cost-beside-accuracy, type: overlaps, why: "shared: cost is weighed with success, never instead of it; differs: that one reports cost beside accuracy, this one shapes a training reward by it"}
---
When a training reward also penalizes cost, such as turns taken, comparing cost only among samples that reached the same reward is one design; choose by the permitted tradeoff and full cost, without discouraging needed checking or recovery.

## Implementations
- sources/repos/MSR-Orchard__execcritic.md: source of the same-tier-turn-penalty technique; no separate instance

## History
- 2026-11-17 f-b98: created (verifier b98, log 14275): no idea covered shaping a training reward by cost only among equally successful samples; same-tier-turn-penalty is not a way to carry out cost-beside-accuracy (reporting cost against cheap baselines); placed under wasted-model-calls, the closest hub
- 2026-11-22 b176: efficiency-advantage-on-edit-turns attached as technique: second independent source sources/repos/facebookresearch__context-language-models.md (second-source pass)
- 2026-11-27 improving-the-harness closeout: statement and display name revised per improving-the-harness/6 (sources/owner/2026-11-27-walkthrough-improving-the-harness-6-objectives-and-signals.md; review/improving-the-harness-6-idea-rewordings-2026-11-27.md); Atlas recording at the improving-the-harness theme closeout.
