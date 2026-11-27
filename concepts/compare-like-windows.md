---
name: "A live before-and-after comparison needs comparable conditions or a qualified claim"
aliases: [comparable task mix, comparison window]
kind: principle
parent: null
theme: evaluation
hubs:
  - {hub: unattributed-results, role: primary}
relations:
  - {to: "ablation-ladder", type: "contrasts", why: "that one isolates a part by adding or removing ingredients on fixed tasks where its contribution matters; this one judges a change to a live system across time, which needs comparable windows or another suitable design, or a qualified claim"}
---
Judge a change to a live system with comparable windows, fixed cohorts, concurrent controls or another suitable design, qualifying remaining confounds. A demonstrated defect's repair can justify the fix, not a general gain.

## Implementations
- notes/items/gh-qoderai-better-harness.md: an intervention ledger flags each comparison window comparable, unverified or not-comparable, and counts a change effective only with comparable before and after windows (unmeasured)
- sources/repos/theseus-labs-rsi__SelfImprove-Bench.md: the ported evolver prompt judges regressions only on same-task parent and candidate scores, never across different training tasks as one evaluation set (unmeasured)

## History
- 2026-11-16 f-b47: created (verifier b47, log 6936): the b47 store_gap said no idea states it, which makes it new, not an attach to ablation-ladder (adding ingredients one at a time, not comparable windows); before-after-windows-must-match moved here
- 2026-11-16 b64: security-commits-rarely-cut-scanned-risk (evidence+) attached from the skill-evolution mining study; statement unchanged
- 2026-11-17 f-b64: security-commits-rarely-cut-scanned-risk detached (verifier b64, log 9911); statement unchanged
- 2026-11-17 b81: fixed-cohort-rules-out-mix-shift (technique) attached from the enterprise tool-routing paper; statement unchanged
- 2026-11-18 b159: Implementations line from the SelfImprove-Bench repo study; statement unchanged
- 2026-11-27 evaluation closeout: statement and display name revised per evaluation/7 (sources/owner/2026-11-27-walkthrough-evaluation-7-attribution-and-cost.md; review/evaluation-7-idea-rewordings-2026-11-27.md); relation why (to ablation-ladder) revised per evaluation/7 (sources/owner/2026-11-27-walkthrough-evaluation-7-attribution-and-cost.md; review/evaluation-7-metadata-2026-11-27.json); Atlas recording at the evaluation theme closeout.
