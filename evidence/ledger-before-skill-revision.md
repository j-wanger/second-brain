---
name: Diagnose into ledgers before revising a skill, escalate on repeats
kind: technique
attached_to:
  - {to: feedback-names-the-failure, as: technique}
---
Before editing a skill, write a verifier contract, a failure ledger and a preserve ledger. If the same failure type repeats across attempts, escalate to method-level repair rather than adding cautionary prose; each revision keeps a concrete execution anchor.

## Sources
- sources/repos/zealgoswami-lab__skillreducer.md: src/skillrevise/method/revision.py prompt rules (unmeasured)

## History
- 2026-11-18 b165: created from the skillreducer reimplementation repo study
