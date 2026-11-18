---
name: Each claim is a typed evidence atom whose locator must resolve
kind: technique
attached_to:
  - {to: quote-bound-judgment, as: technique}
---
Each claim becomes an atom with a closed type and a locator; reject it at proposal if the locator does not resolve, then check it mechanically or by an isolated model seeing only the claim and cited slice.

## Sources
- notes/items/arxiv-org-abs-2610-17724.md: twelve closed types; an award must cite a verified atom
- sources/repos/rsanayei__Sauron.md: evidence_store.py resolves each locator against the episode itself, not the worker's view, then verifies deterministically or by an isolated model

## History
- 2026-11-16 b43: created from the Sauron evidence-first verifier paper
- 2026-11-18 b153: Sources line from the Sauron repo study; statement unchanged
