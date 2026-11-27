---
name: A review surface can raise speed, confidence or liking without accuracy
aliases: [review UI accuracy test, review surface evaluation, satisfaction is not oversight]
kind: principle
parent: measure-checker-on-a-panel
theme: review-surface
hubs:
  - {hub: unchecked-verdicts, role: primary}
relations:
  - {to: "measure-tool-benefit-not-perceived", type: "contrasts", why: "shared: experience, speed and correctness answer different questions; differs: that one assesses relevant benefits and effort across the workflow, while here speed alone does not establish reviewer accuracy"}
  - {to: approval-counts-as-oversight-only-when-tested, type: supports, why: "a review surface that raises speed or confidence without accuracy produces approvals that are not a real check"}
---
A review surface for agent work can raise review speed, reviewer confidence or ratings while reviewers' accuracy does not, so none of those shows the surface helps.

## Implementations
- sources/web/arxiv-2602-16844.md: a trace-review interface for web-agent runs was tested on reviewers' speed, accuracy and confidence, and only accuracy showed it did not help

## Notes
- Both samples are small or crowd-based (n=12; N=199 on a nutrition-style task); neither planted errors, so the known verdicts came from the tasks' ground truth.

## History
- 2026-11-24 b187: created in the b187 promotion pass from two independent web sources (MSR 2026, Harvard CSCW 2021); closes holds log 23497 and 23494. Stated as accuracy on known verdicts, not detection of planted errors, per the f-b186 correction (log 23519). Theme review-surface (owner's new theme) is not yet in the lint's theme list, so verification stands in.
- 2026-11-24 f-b187: verifier b187 (log 23524): made a child of measure-checker-on-a-panel, whose statement covers any checker; scoring a reviewer-plus-surface on known right and wrong items is that rule applied, so the statement and name now say only what this adds (speed, confidence and ratings mislead)
- 2026-11-24 b189: refined with Anthropic's planted dangerous permission prompt study; statement unchanged
- 2026-11-24 f-b189: verifier b189 (log 23586): Anthropic's planted dangerous-prompt line moved to planted-ground-truth, whose statement is the method used (one known item hidden in an ordinary session and scored exactly); this idea's speed, confidence and ratings claim was not tested; statement unchanged
- 2026-11-27 evaluation closeout: relation why (to measure-tool-benefit-not-perceived) revised per evaluation/8 (sources/owner/2026-11-27-walkthrough-evaluation-8-real-use-and-human-effort.md; review/evaluation-8-metadata-2026-11-27.json); Atlas recording at the evaluation theme closeout.
