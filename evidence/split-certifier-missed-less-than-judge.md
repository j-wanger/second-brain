---
name: A split-information certifier that could abstain missed far fewer conflicts than a full-access judge
kind: finding
attached_to:
  - {to: checker-sees-intent-not-code, as: evidence+}
  - {to: grader-surfaces-uncertainty, as: evidence+}
---
On 349 SWE-bench tasks with one test mutated, SpecGuard detected 57.0%, missed 8.1% and was inconclusive on 34.9%; a full-access k=5 judge missed 39.8% and never abstained. On clean originals SpecGuard falsely flagged 6.0%, inconclusive 18.3%.

## Sources
- notes/items/arxiv-org-abs-2610-09159.md: SpecGuard section 5; value semantics only; fixture-dependent tasks certified only 25%

## History
- 2026-11-17 b75: created from SpecGuard
- 2026-11-18 b149: Sources line from the SpecGuard repo study
- 2026-11-18 f-b149: verifier b149 (log 19981): the paper note already cites the same 0.570/0.081/0.349 and judge results; the paper note of the same study (this repository is its artifact) already holds this on the item, so one study was cited twice; prmbiy__specguard line removed; statement unchanged
