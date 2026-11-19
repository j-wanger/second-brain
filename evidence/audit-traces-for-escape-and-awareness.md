---
name: Audit traces for escape and awareness with quoted evidence
kind: technique
attached_to:
  - {to: minimize-eval-to-production-gap, as: technique}
---
After a run, scan a self-evolving harness's trace and authored files for escape (sockets, subprocesses, reading the experiment's source) and for signs it knows it is an experiment; report quoted evidence, and read a clean audit as nothing found.

## Sources
- sources/repos/proteus-evolve__Proteus.md: proteus/measure/audit.py

## History
- 2026-11-18 b150: created from the Proteus repo study
- 2026-11-19 f-lens-xf: blind recheck 2026-11-19 (exp-verifier-lens-cross-family, b150 log 20004): the observed miss (one aware seed matched no pattern) removed from the Sources line and stored as its own finding, awareness-audit-missed-an-aware-seed (evidence-)
