---
name: A spec audit sent a sixth of features back for spec or test changes
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
A spec sufficiency audit of 199 features found 164 OK, 23 needing spec changes and 12 needing test changes; about half the candidates a deterministic survey surfaced proved derivable, so verdicts stayed manual.

## Sources
- notes/items/gh-cooperbench-cooperbench.md: dataset/SPEC_AUDIT.md and scripts/spec_audit_survey.py
- sources/repos/cooperbench__CooperBench.md: the deeper repo study; the same file's corpus section says 174 of 199 needed nothing, against the status count of 164

## History
- 2026-11-16 b27: created from the CooperBench repo
- 2026-11-17 b120: Sources line from the CooperBench repo study; statement unchanged
