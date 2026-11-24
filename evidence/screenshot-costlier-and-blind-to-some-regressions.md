---
name: A screenshot cost more per look than structured checks and could not show 3 of 8 regressions
kind: finding
attached_to:
  - {to: tool-interface-is-context, as: evidence+}
---
At a 1280×800 viewport a screenshot costs 1365 image tokens per look, against about 138 for a console check and 250 for a network check; pixels cannot show 3 of 8 regressions (swallowed 500, console error, hung request).

## Sources
- sources/repos/reticlehq__reticle.md: bench/METRIC.md; image tokens from the provider's formula, text tokens an o200k proxy (±~20%); no screenshot-agent loop was run; one demo app

## History
- 2026-11-23 b179: created from Reticle note item 40 (measurement lens)
