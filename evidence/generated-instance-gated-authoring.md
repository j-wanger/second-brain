---
name: Generated benchmark instances pass execution checks, then an audit that fails closed
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
Admit a model-authored benchmark instance only after execution checks pass, with at most 2 correction rounds fed the failing checks, then a separate model audit in which a missing or unparseable verdict counts as a fail.

## Sources
- sources/repos/rm206__ParallACT_data_and_code.md: authoring/pipeline.py; the audit checks independence and the blind rule; unmeasured

## History
- 2026-11-18 b153: created from the ParallACT repo study
