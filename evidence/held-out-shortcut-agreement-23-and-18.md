---
name: Mechanical check shortcuts agreed with model verdicts on held-out cases, except one
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
Artifact-existence routing agreed with historical model verdicts on 23 of 23 held-out atoms and shipped; tool-argument routing disagreed on 2 of 18, both false positives, and was reverted. Agreement is against model verdicts, not human labels.

## Sources
- sources/repos/rsanayei__Sauron.md: evidence_store.py code comments; 23 and 18 held-out atoms

## History
- 2026-11-18 f-b153: created from the Sauron repo study (verifier b153, log 20386): a technique's measured result gets its own finding, attached to the idea the technique carries out
