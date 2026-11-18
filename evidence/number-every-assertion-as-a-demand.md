---
name: Number every test assertion and require a supported or unsupported mark for each
kind: technique
attached_to:
  - {to: score-each-demand, as: technique}
---
Parse every assert, assert-style call and raises in the selected tests into a numbered demand with code; the agent must mark each demand supported or unsupported with a reason, and origin tags ([literal], [omitted], [generated]) stop invented values.

## Sources
- notes/items/arxiv-org-abs-2610-09159.md: SpecGuard discovery.py and artifacts.py

## History
- 2026-11-17 b75: created from SpecGuard
- 2026-11-18 b149: Sources line from the SpecGuard repo study
- 2026-11-18 f-b149: verifier b149 (log 19990): the paper note already cites this repository's discovery and artifact code; the paper note of the same study (this repository is its artifact) already holds this on the item, so one study was cited twice; prmbiy__specguard line removed; statement unchanged
