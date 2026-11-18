---
name: No-summary rollover spent a sixth of one session's cost on overlapping tokens
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
In one owner-reported session with 20 no-summary context rollovers, about 16% of cost went to overlapping tokens; no quality benefit over model-summary compaction was measured.

## Sources
- notes/items/gh-fitchmultz-pi-posthorse.md: Posthorse docs/rollover-cache-cost.md; one session, owner-reported
- sources/repos/fitchmultz__pi-posthorse.md: the investigation repeats the owner's issue: 20 rollovers, 4,737,838 estimated overlapping tokens across 29 requests, about $42.5 of $261.2; one session, attribution not verified

## History
- 2026-11-17 b75: created from Posthorse
- 2026-11-17 b125: Sources line added from the Posthorse repo study
