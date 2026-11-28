---
name: "Start a review with what the decision needs; use layers when they help"
aliases: ["progressive disclosure for review", "decision-relevant first view"]
kind: pattern
parent: null
theme: review-surface
hubs:
  - {hub: unchecked-verdicts, role: primary}
relations:
  - {to: plans-open-top-down, type: overlaps, why: "shared: what a reader of agent output meets first; differs: that one fits a plan's opening to planning needs, this one fits any review's first view and route to detail"}
  - {to: agent-text-stands-alone, type: overlaps, why: "shared: agent-written text a person reads; differs: that one governs text left in the repository, this one what a reviewer sees first and how they reach more detail"}
---
Start a review with what matters for the decision and make supporting detail easy to reach; layers can help, and a simple view may suffice. Full detail up front can overload a reader, and a summary alone can hide errors.

## Implementations
- sources/web/nngroup-com-articles-progressive-disclosure.md: show a few of the most important options first and defer the rest, with an obvious way to the secondary level; not for interdependent steps (unmeasured practitioner guidance); policy note (review-surface/2): layers where they help, a simple view where it shows everything needed

## Notes
- Support is bounded: unmeasured practitioner guidance, qualitative participant remarks, observations from a small web-agent study (n=12), one crowd study whose full-trace arm used a different model, and one mined-PR association. No study compared layered with flat review content.

## History
- 2026-11-24 b187: created in the b187 promotion pass from three independent web sources (NN/g, a CHI 2025 plan study, MSR 2026); closes holds log 23504 and 23380. plans-open-top-down may be a case of this one (owner to decide a parent link). Theme review-surface (owner's new theme) is not yet in the lint's theme list, so verification stands in.
- 2026-11-27 review-surface closeout: statement and display name revised per review-surface/2 (sources/owner/2026-11-27-walkthrough-review-surface-2-presentation-and-roles.md; review/review-surface-2-idea-rewordings-2026-11-27.md); aliases revised per review-surface/2 (sources/owner/2026-11-27-walkthrough-review-surface-2-presentation-and-roles.md; review/review-surface-2-metadata-2026-11-27.json); relation why (to plans-open-top-down) revised per review-surface/2 (sources/owner/2026-11-27-walkthrough-review-surface-2-presentation-and-roles.md; review/review-surface-2-metadata-2026-11-27.json); relation why (to agent-text-stands-alone) revised per review-surface/2 (sources/owner/2026-11-27-walkthrough-review-surface-2-presentation-and-roles.md; review/review-surface-2-metadata-2026-11-27.json); Implementations line (sources/web/nngroup-com-articles-progressive-disclosure.md) revised per review-surface/2 (sources/owner/2026-11-27-walkthrough-review-surface-2-presentation-and-roles.md; review/review-surface-2-metadata-2026-11-27.json); Notes line (support) revised per review-surface/2 (sources/owner/2026-11-27-walkthrough-review-surface-2-presentation-and-roles.md; review/review-surface-2-metadata-2026-11-27.json); Atlas recording at the review-surface theme closeout.
