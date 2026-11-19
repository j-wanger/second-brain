---
name: A judge used as reward needs graded verdicts, not pass/fail
aliases: [binarization blind spot, three-grade rubric]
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
When a model judge's per-criterion verdicts are an optimization reward, pass/fail verdicts cannot show a policy stretching its scores away from the cutoff; at least three grades can. One binary criterion reopens the gap.

## Implementations
- notes/items/arxiv-org-abs-2609-35797.md: proves that any monotone transform keeping the cutoff fixed changes no binary verdict, and that a second threshold forces it to be the identity; tested with GRPO on a small model and a fixed seven-criterion judge
- sources/repos/SleepyWithoutCoffee__CATJudge.md: a judge used as a reward manager must give a strictly binary PASS or NOT_PASS, with partial pass forbidden (the case to avoid, unmeasured)

## History
- 2026-11-17 b82: created from Binarization Flattens the Score Space (arXiv 2609.35797); no idea covered the verdict scale of a judge used as reward
- 2026-11-17 b105: refined with the CATJudge repo study; statement unchanged
