---
name: Split what the spec writer and the test reader each see
kind: technique
attached_to:
  - {to: checker-sees-intent-not-code, as: technique}
---
To check tests against a task description, one agent writes a spec from the description and a source copy with the selected tests removed; separate agents transcribe the tests and connect them to the spec without ever seeing the description.

## Sources
- notes/items/arxiv-org-abs-2610-09159.md: SpecGuard agents.py and workspace.py; the connecting agent caused 69% of wrong verdicts

## History
- 2026-11-17 b75: created from SpecGuard
- 2026-11-18 b149: Sources line from the SpecGuard repo study
- 2026-11-18 f-b149: verifier b149 (log 19986): the paper note already cites SpecGuard agents.py and workspace.py; the paper note of the same study (this repository is its artifact) already holds this on the item, so one study was cited twice; prmbiy__specguard line removed; statement unchanged
