---
name: A replay verdict naming contradictions cost more to read but stayed far below a model re-drive
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
Once a deterministic suite replay's verdict named contradictions and unreached routes, reading it cost 365 tokens at two flows and 483 at four instead of 47; against a model re-driving each flow, the advantage fell from 2574x to 251x.

## Sources
- sources/repos/reticlehq__reticle.md: bench/SCORECARD.md; two and four flows only; the model re-drive figure is a hardcoded estimate of about 30k tokens a flow, not a compiled suite

## History
- 2026-11-23 b179: created from Reticle note item 38 (measurement lens)
