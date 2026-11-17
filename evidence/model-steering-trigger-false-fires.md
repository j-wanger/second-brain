---
name: A model-classifier steering trigger false-fired on unfinished work
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
A model classifier used to trigger mid-run steering notes fired its "broke the brief" mode on work that was merely unfinished, as its own README admits.

## Sources
- notes/items/dbreunig-com-2026-10-24-the-state-of-context-engineering-html.md: pi-mast-steer README; thresholds were fit on multi-agent logs

## History
- 2026-11-16 b53: created from pi-mast-steer via Breunig's post
