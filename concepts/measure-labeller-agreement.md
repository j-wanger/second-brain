---
name: "Check consequential or ambiguous human labels independently"
aliases: [inter-annotator agreement, human label noise]
kind: principle
parent: null
theme: evaluation
hubs:
  - {hub: ground-truth-unknown, role: primary}
relations:
  - {to: label-independent-of-compared-systems, type: overlaps, why: "shared: how ground-truth labels are made; differs: that one is which items get labelled, this one how reliable the people's labels are"}
  - {to: independent-verifier, type: supports, why: "a judge's measured agreement with people means little without the people's agreement with each other"}
---
Human labels used as ground truth can be noisy. For consequential or ambiguous labels, use a suitable independent check, such as people labelling an overlapping sample and resolving disagreements; agreement alone does not prove correctness.

## Implementations
- notes/items/arxiv-org-abs-2509-25370.md: ten annotators labelled the earliest critical error in failed runs and reported their kappa, which was only moderate
- sources/repos/ARiSE-Lab__understanding-apr-agents.md: a clone-type judge's agreement with a human is reported beside the agreement between the two humans

## History
- 2026-11-19 b168: created by the promotion pass (theme gap: human labelling protocol); the proposed clauses on settling disputes by sharpening the criterion and on agreement bounding a judge's match were left out, since no attached finding measures either
- 2026-11-19 f-b168: verifier b168 (log 22448): 'are themselves noisy' reworded to 'can be noisy': only one attached study shows moderate human agreement (kappa 0.55), the others report high agreement; comment-type-judge-moderate-agreement and annotation-judge-near-human-agreement attached
- 2026-11-27 evaluation closeout: statement and display name revised per evaluation/5 (sources/owner/2026-11-27-walkthrough-evaluation-5-reference-and-run-integrity.md; review/evaluation-5-idea-rewordings-2026-11-27.md); Atlas recording at the evaluation theme closeout.
