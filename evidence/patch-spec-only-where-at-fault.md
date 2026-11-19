---
name: Patch the spec only where a failure is the spec's fault
kind: technique
attached_to:
  - {to: task-instruction-matches-hidden-tests, as: technique}
---
Write the spec from reference tests, then run trial builds and suites; attribute each failure to the executable, spec underspecification, spec contradiction, error, infra or unknown, and patch the spec only where the spec is at fault.

## Sources
- notes/items/gh-eth-sri-testsuitebench.md: paper 2.1, 2.3; spec_improvement.py and failure_attribution.py; unmeasured
- sources/repos/eth-sri__testsuitebench.md: iteration_polish.py feeds candidate failures, reference-failing generated tests and surviving mutants; every added literal must come from running the reference, and no entry is resolved by weakening a requirement

## History
- 2026-11-16 f-b27: created (verifier b27, missed item): the extraction kept only the classifier's quote rule and dropped the spec-repair loop it serves
- 2026-11-17 b124: Sources line from the TestSuiteBench repo study
- 2026-11-19 b170: moved from score-each-demand to task-instruction-matches-hidden-tests (consolidation): member of the new idea task-instruction-matches-hidden-tests: rule 6 sibling of write-spec-from-hidden-tests: a spec written from reference tests and repaired where it mismatches them; task construction, not scoring each demand
