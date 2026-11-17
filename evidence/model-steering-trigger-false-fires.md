---
name: A model-classifier steering trigger false-fired on unfinished work
status: dropped
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
A model classifier used to trigger mid-run steering notes fired its "broke the brief" mode on work that was merely unfinished, as its own README admits.

## Sources
- notes/items/dbreunig-com-2026-10-24-the-state-of-context-engineering-html.md: pi-mast-steer README; thresholds were fit on multi-agent logs

## History
- 2026-11-16 b53: created from pi-mast-steer via Breunig's post
- 2026-11-16 f-b53: dropped (verifier b53, log 7951): one admitted false-fire mode with no code trigger compared does not show code beats model judgment; kept as an unmeasured case-to-avoid line on deterministic-baseline-first
