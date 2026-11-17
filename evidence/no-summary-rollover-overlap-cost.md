---
name: No-summary rollover spent a sixth of one session's cost on overlapping tokens
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
In one owner-reported session with 20 no-summary context rollovers, about 16% of cost went to overlapping tokens; no quality benefit over model-summary compaction was measured.

## Sources
- notes/items/gh-fitchmultz-pi-posthorse.md: Posthorse docs/rollover-cache-cost.md; one session, owner-reported

## History
- 2026-11-17 b75: created from Posthorse
