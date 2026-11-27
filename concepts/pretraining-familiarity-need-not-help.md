---
name: "A codebase likely seen in pretraining need not get better model work"
aliases: [open versus closed codebase, pretraining familiarity]
kind: principle
parent: null
theme: evaluation
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: "benchmark-contamination", type: "contrasts", why: "shared: what the model saw in pretraining; differs: there memorised answers to fixed public test items can inflate a score, here one two-organization comparison found no significant advantage from likely codebase familiarity, not proof of equivalence or absence"}
---
A codebase's likely presence in pretraining data need not make a model's work on it more useful; one two-organization comparison found no significant advantage. Do not assume familiarity helps or hurts without evidence.

## Implementations
- notes/items/arxiv-org-abs-2411-07091.md: RevMate ran one review-comment pipeline at an open codebase likely in pretraining and a closed one, and compared how reviewers received the comments

## History
- 2026-11-17 f-fix-b63: created (verifier fix-b63, log 10378): no idea covered whether a codebase's likely presence in pretraining changes how useful a model's work on it is (f-b62 store_gap), which makes the outcome new for a measured finding; open-source-codebase-no-review-advantage restored and attached
- 2026-11-18 f-assess: contrasts relation to benchmark-contamination added (assessment item 6); statement unchanged
- 2026-11-27 evaluation closeout: statement revised per evaluation/4 (sources/owner/2026-11-27-walkthrough-evaluation-4-test-claims.md; review/evaluation-4-idea-rewordings-2026-11-27.md); relation why (to benchmark-contamination) revised per evaluation/4 (sources/owner/2026-11-27-walkthrough-evaluation-4-test-claims.md; review/evaluation-4-metadata-2026-11-27.json); Atlas recording at the evaluation theme closeout.
