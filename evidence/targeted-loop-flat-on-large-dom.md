---
name: On a large page, a targeted verify loop stayed 13x cheaper than one snapshot
kind: finding
attached_to:
  - {to: tool-interface-is-context, as: evidence+}
---
On a non-virtualized grid, a find, act and assert loop against the success signal cost about 279 tokens against 3,636 for one full-page snapshot (13×), flat from 800 to 5,000 rows.

## Sources
- sources/repos/reticlehq__reticle.md: bench/SCORECARD.md; one synthetic large-page app, o200k token proxy, a scripted loop with no model in it; narrow-queries-cut-observation-tokens is the same comparison on a small page

## History
- 2026-11-23 b179: created from Reticle note item 41 (measurement lens)
