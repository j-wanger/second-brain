---
name: "Graded judge verdicts can expose stretches pass/fail hides"
aliases: ["binarization blind spot", "graded judge verdicts"]
kind: principle
parent: null
theme: improving-the-harness
hubs:
  - {hub: unchecked-verdicts, role: primary}
  - {hub: self-improvement-stalls, role: also}
relations:
  - {to: keep-detectors-out-of-the-objective, type: borrows_from, why: "an optimizer exploits what the judged channel cannot see; here the judge is the reward, so the advice is to shrink what it cannot see"}
  - {to: measure-checker-on-a-panel, type: overlaps, why: "shared: a judge driving optimization needs evidence from outside its verdicts; differs: this one is about the verdict scale, that one about how to rate the grader"}
---
When a model judge's per-criterion verdicts are an optimization reward, pass/fail verdicts can hide a policy stretching scores away from the cutoff, and graded verdicts can expose it where grades are meaningful and reliably judged; no scale guarantees gaming resistance.

## Implementations
- notes/items/arxiv-org-abs-2609-35797.md: proves that any strictly increasing transform keeping the cutoff fixed changes no binary verdict, and that, within its latent one-factor model's positive-stretch family, a second threshold forces the identity; tested with GRPO on a small model and a fixed seven-criterion judge
- sources/repos/SleepyWithoutCoffee__CATJudge.md: a contrasting binary implementation: a judge used as a reward manager gives a strictly binary PASS or NOT_PASS, partial pass forbidden (unmeasured; no verdict on binary rewards in general)

## History
- 2026-11-17 b82: created from Binarization Flattens the Score Space (arXiv 2609.35797); no idea covered the verdict scale of a judge used as reward
- 2026-11-17 b105: refined with the CATJudge repo study; statement unchanged
- 2026-11-27 improving-the-harness closeout: statement and display name revised per improving-the-harness/6 (sources/owner/2026-11-27-walkthrough-improving-the-harness-6-objectives-and-signals.md; review/improving-the-harness-6-idea-rewordings-2026-11-27.md); aliases revised per improving-the-harness/6 (sources/owner/2026-11-27-walkthrough-improving-the-harness-6-objectives-and-signals.md; review/improving-the-harness-6-metadata-2026-11-27.json); Implementations line (notes/items/arxiv-org-abs-2609-35797.md) revised per improving-the-harness/6 (sources/owner/2026-11-27-walkthrough-improving-the-harness-6-objectives-and-signals.md; review/improving-the-harness-6-metadata-2026-11-27.json); Implementations line (sources/repos/SleepyWithoutCoffee__CATJudge.md) revised per improving-the-harness/6 (sources/owner/2026-11-27-walkthrough-improving-the-harness-6-objectives-and-signals.md; review/improving-the-harness-6-metadata-2026-11-27.json); Atlas recording at the improving-the-harness theme closeout.
