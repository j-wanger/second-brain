---
name: Group judgments that share evidence when each result stays clear
aliases: [criterion clustering, judging batch size]
kind: tradeoff
parent: null
theme: verification
hubs:
  - {hub: wasted-model-calls, role: primary}
  - {hub: unchecked-verdicts, role: also}
relations:
  - {to: generation-unit-size-matters, type: overlaps, why: "shared: how much one model call takes on moves the result; differs: this one is judging criteria batched by shared evidence, that one generation"}
---
When a model judges many criteria, grouping those that need the same evidence can share the inspection cost; batching an arbitrary set can dilute attention. Keep a clear result per requirement, and split when grouping hides omissions.

## Implementations
- sources/repos/rsanayei__Sauron.md: a model planner groups criteria into clusters that want the same evidence, capped at 12, and each cluster is judged in one session

## History
- 2026-11-18 b153: created from the Sauron repo study; no idea covered how many judgments to batch per call
- 2026-11-26 verification closeout: statement replaced per the owner's walkthrough answer on verification/3 (sources/owner/2026-11-26-walkthrough-verification-3-check-forms.md); reviewer-accepted wording (review/verification-3-idea-rewordings-2026-11-26.md); unsigned, so a direct edit; display name changed to the reviewer-accepted name
