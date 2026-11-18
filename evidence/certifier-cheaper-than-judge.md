---
name: The conflict certifier cost a third of the judge, and a reference model caught more
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
SpecGuard cost $0.26 per task against $0.84 for the k=5 judge while missing fewer conflicts; a Python reference model that needed paired old and new tests detected 74.8% and missed 3.2%.

## Sources
- notes/items/arxiv-org-abs-2610-09159.md: SpecGuard section 5 and RESULTS.md

## History
- 2026-11-17 b75: created from SpecGuard
- 2026-11-18 b149: Sources line from the SpecGuard repo study
- 2026-11-18 f-b149: verifier b149 (log 19983): the paper note's line already cites RESULTS.md for this cost; the paper note of the same study (this repository is its artifact) already holds this on the item, so one study was cited twice; prmbiy__specguard line removed; statement unchanged
