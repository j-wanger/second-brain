---
name: With trust labels shown, quarantining flagged writes added nothing measurable
kind: finding
attached_to:
  - {to: content-keeps-its-trust-tier, as: evidence+}
  - {to: write-provenance-gate, as: evidence-}
---
In a preregistered memory-poisoning eval on three frontier models, quarantining or suppressing flagged writes cut no measurable attack success once trust labels were shown, while removing the labels raised attack success.

## Sources
- sources/repos/garrytan__gbrain.md: docs/guides/memory-trust.md; the numbers live in a separate eval repo not read here

## History
- 2026-11-17 b126: created from the gbrain repo study
