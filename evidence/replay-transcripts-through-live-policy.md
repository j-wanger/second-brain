---
name: Audit past sessions by replaying them through the live policy engine
kind: technique
attached_to:
  - {to: score-process-from-the-log, as: technique}
---
Audit past sessions by replaying stored transcripts through the live policy engine as synthetic hook events, beside counting-only waste detectors such as re-reading a file within 5 calls of editing it or sleeping 30 s or more.

## Sources
- sources/repos/FailproofAI__failproofai.md: src/audit replay.ts and detectors; detectors count and never enforce; unmeasured

## History
- 2026-11-17 b93: created from the failproofai repo study
