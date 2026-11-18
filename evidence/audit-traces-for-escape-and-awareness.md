---
name: Audit traces for escape and awareness with quoted evidence
kind: technique
attached_to:
  - {to: minimize-eval-to-production-gap, as: technique}
---
After a run, scan a self-evolving harness's trace and authored files for escape (sockets, subprocesses, reading the experiment's source) and for signs it knows it is an experiment; report quoted evidence, and read a clean audit as nothing found.

## Sources
- sources/repos/proteus-evolve__Proteus.md: proteus/measure/audit.py; recall limited by construction: one aware seed matched no pattern and was caught by a person

## History
- 2026-11-18 b150: created from the Proteus repo study
