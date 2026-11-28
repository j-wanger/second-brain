---
name: "Judge a review surface by its intended benefit; speed or liking is not accuracy"
aliases: ["review surface evaluation", "intended-benefit test", "satisfaction is not oversight"]
kind: principle
parent: measure-checker-on-a-panel
theme: review-surface
hubs:
  - {hub: unchecked-verdicts, role: primary}
relations:
  - {to: "measure-tool-benefit-not-perceived", type: "contrasts", why: "shared: experience, speed and correctness answer different questions; differs: that one assesses relevant benefits and effort across the workflow, while here speed alone does not establish reviewer accuracy"}
  - {to: approval-counts-as-oversight-only-when-tested, type: supports, why: "a gain in review speed or confidence alone does not establish that the resulting approvals provide effective oversight"}
---
A review surface can raise speed, confidence or ratings without raising reviewers' accuracy. Judge it by its intended benefit: usability and effort gains count while required quality holds, but they alone do not show better review or oversight.

## Implementations
- sources/web/arxiv-2602-16844.md: a trace-review interface for web-agent runs was tested on reviewers' speed, accuracy and confidence: errors were found faster with no meaningful accuracy gain (n=12; non-detection, not shown equivalence), and confidence rose most on wrong answers; policy note (review-surface/5): speed can be a legitimate benefit while required quality holds

## Notes
- Both samples are small or crowd-based (n=12; N=199 on a nutrition-style task); neither planted errors, so the known verdicts came from the tasks' ground truth.

## History
- 2026-11-24 b187: created in the b187 promotion pass from two independent web sources (MSR 2026, Harvard CSCW 2021); closes holds log 23497 and 23494. Stated as accuracy on known verdicts, not detection of planted errors, per the f-b186 correction (log 23519). Theme review-surface (owner's new theme) is not yet in the lint's theme list, so verification stands in.
- 2026-11-24 f-b187: verifier b187 (log 23524): made a child of measure-checker-on-a-panel, whose statement covers any checker; scoring a reviewer-plus-surface on known right and wrong items is that rule applied, so the statement and name now say only what this adds (speed, confidence and ratings mislead)
- 2026-11-24 b189: refined with Anthropic's planted dangerous permission prompt study; statement unchanged
- 2026-11-24 f-b189: verifier b189 (log 23586): Anthropic's planted dangerous-prompt line moved to planted-ground-truth, whose statement is the method used (one known item hidden in an ordinary session and scored exactly); this idea's speed, confidence and ratings claim was not tested; statement unchanged
- 2026-11-27 evaluation closeout: relation why (to measure-tool-benefit-not-perceived) revised per evaluation/8 (sources/owner/2026-11-27-walkthrough-evaluation-8-real-use-and-human-effort.md; review/evaluation-8-metadata-2026-11-27.json); Atlas recording at the evaluation theme closeout.
- 2026-11-27 review-surface closeout: statement and display name revised per review-surface/5 (sources/owner/2026-11-27-walkthrough-review-surface-5-evaluating-the-review-surface.md; review/review-surface-5-idea-rewordings-2026-11-27.md); aliases revised per review-surface/5 (sources/owner/2026-11-27-walkthrough-review-surface-5-evaluating-the-review-surface.md; review/review-surface-5-metadata-2026-11-27.json); relation why (to approval-counts-as-oversight-only-when-tested) revised per review-surface/5 (sources/owner/2026-11-27-walkthrough-review-surface-5-evaluating-the-review-surface.md; review/review-surface-5-metadata-2026-11-27.json); Implementations line (sources/web/arxiv-2602-16844.md) revised per review-surface/5 (sources/owner/2026-11-27-walkthrough-review-surface-5-evaluating-the-review-surface.md; review/review-surface-5-metadata-2026-11-27.json); Atlas recording at the review-surface theme closeout.
