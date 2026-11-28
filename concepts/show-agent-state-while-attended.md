---
name: "Keep a person truthfully informed while an agent's work runs"
aliases: ["agent progress display", "truthful run state", "useful updates"]
kind: pattern
parent: null
theme: review-surface
hubs:
  - {hub: liveness-misjudged, role: primary}
relations:
  - {to: notify-owner-only-when-needed-or-ended, type: overlaps, why: "shared: what an agent's progress tells a person; differs: that one rations pushes from an unattended agent, this one keeps a person truthfully informed of a run's state, input needs and outcome"}
---
While work runs, show a person enough truthful, timely state to understand it, intervene and know the outcome: the distinctions that matter, useful updates and intermediate work where it helps, without requiring fixed labels or live steps.

## Implementations
- sources/web/linear-app-developers-aig.md: Linear's agent guidelines say silence leads to uncertainty and agents should indicate whether they are thinking, waiting for input, executing or finished (unmeasured design guidance, not a universal taxonomy); policy note (review-surface/4): show the state distinctions that matter for the task
- sources/web/arxiv-2602-15569.md: an in-car voice assistant voiced its planned steps and intermediate results while the user waited, against silent operation with a final-only response (simulated multi-step processing; perceived experience outcomes, not oversight accuracy)

## Notes
- Support is bounded: one in-car study with perceived measures (speed, trust, UX, task load; not errors caught), one small coding-agent trace study on recorded runs (comprehension and error localization, not live catches; most participants reviewed after completion) and one unmeasured vendor guideline. The in-car study's suggestion to taper verbosity as reliability is shown has one source and is left out.

## History
- 2026-11-24 b187: created in the b187 promotion pass from two independent web sources (CHI 2026 in-car study; Linear's agent guidelines); closes holds log 23489 and 23505; the agent-disclosure clause of the Linear note is left out (one unmeasured source). Theme review-surface (owner's new theme) is not yet in the lint's theme list, so verification stands in.
- 2026-11-27 review-surface closeout: statement and display name revised per review-surface/4 (sources/owner/2026-11-27-walkthrough-review-surface-4-progress-and-completion.md; review/review-surface-4-idea-rewordings-2026-11-27.md); aliases revised per review-surface/4 (sources/owner/2026-11-27-walkthrough-review-surface-4-progress-and-completion.md; review/review-surface-4-metadata-2026-11-27.json); relation why (to notify-owner-only-when-needed-or-ended) revised per review-surface/4 (sources/owner/2026-11-27-walkthrough-review-surface-4-progress-and-completion.md; review/review-surface-4-metadata-2026-11-27.json); Implementations line (sources/web/linear-app-developers-aig.md) revised per review-surface/4 (sources/owner/2026-11-27-walkthrough-review-surface-4-progress-and-completion.md; review/review-surface-4-metadata-2026-11-27.json); Implementations line (sources/web/arxiv-2602-15569.md) revised per review-surface/4 (sources/owner/2026-11-27-walkthrough-review-surface-4-progress-and-completion.md; review/review-surface-4-metadata-2026-11-27.json); Notes line (support) revised per review-surface/4 (sources/owner/2026-11-27-walkthrough-review-surface-4-progress-and-completion.md; review/review-surface-4-metadata-2026-11-27.json); Atlas recording at the review-surface theme closeout.
