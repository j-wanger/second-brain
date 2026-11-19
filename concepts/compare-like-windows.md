---
name: A before-and-after comparison counts only over comparable windows
aliases: [comparable task mix, comparison window]
kind: principle
parent: null
theme: evaluation
hubs:
  - {hub: unattributed-results, role: primary}
relations:
  - {to: ablation-ladder, type: contrasts, why: "that one isolates a part by adding ingredients one at a time on fixed tasks; this one credits a change made to a live system by comparing time windows, which holds only when the windows match"}
---
Count a change to a live system as effective only when its before and after windows are comparable, such as in task mix. A repair seen within one window shows the repaired state, not that the change worked.

## Implementations
- notes/items/gh-qoderai-better-harness.md: an intervention ledger flags each comparison window comparable, unverified or not-comparable, and counts a change effective only with comparable before and after windows (unmeasured)
- sources/repos/theseus-labs-rsi__SelfImprove-Bench.md: the ported evolver prompt judges regressions only on same-task parent and candidate scores, never across different training tasks as one evaluation set (unmeasured)

## History
- 2026-11-16 f-b47: created (verifier b47, log 6936): the b47 store_gap said no idea states it, which makes it new, not an attach to ablation-ladder (adding ingredients one at a time, not comparable windows); before-after-windows-must-match moved here
- 2026-11-16 b64: security-commits-rarely-cut-scanned-risk (evidence+) attached from the skill-evolution mining study; statement unchanged
- 2026-11-17 f-b64: security-commits-rarely-cut-scanned-risk detached (verifier b64, log 9911); statement unchanged
- 2026-11-17 b81: fixed-cohort-rules-out-mix-shift (technique) attached from the enterprise tool-routing paper; statement unchanged
- 2026-11-18 b159: Implementations line from the SelfImprove-Bench repo study; statement unchanged
