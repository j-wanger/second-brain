---
name: An outcome scorer that read one log form scored a run 8 instead of 16
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
A scorer of expected ingest outcomes credited attachments under only one of two logged slug forms, scoring one run 8 of 21; crediting both forms gave 16, and re-scoring an earlier round still gave 16 of 21.

## Sources
- sources/runs/exp-index-size.md: own run; corrected after the run, before comparing arms

## History
- 2026-11-18 b166: created from own run exp-index-size
