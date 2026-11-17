---
name: Key cached detector results by the executable's hash
kind: technique
attached_to:
  - {to: record-harness-version, as: technique}
---
Key cached evaluation results by the SHA-256 of the exact detector executable, so a rebuilt binary never reuses an older build's outputs; a cache keyed by item alone, with a version string in the result, could silently reuse them.

## Sources
- sources/repos/MykytaStel__repopilot.md: scripts/integrity_corpus_eval.py and the feature-first dataset audit, which found the earlier per-PR cache could reuse old detector output

## History
- 2026-11-17 b99: created from the RepoPilot repo study
- 2026-11-17 f-b99: statement's last clause reworded (verifier b99, log 14402): the source names a risk the old cache could reuse old output, not an observed event
