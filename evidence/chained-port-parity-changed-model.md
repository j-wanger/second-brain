---
name: Two ports matched originals only through a chain that changed model per link
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
Two benchmark ports matched their originals only through an intermediate adapter, with a different model per link: 22.8% vs 21.6% then 40.7% vs 38.1%, and 32.2% vs 31.2% then 55.5% vs 55.5%; original and final port never shared a model.

## Sources
- sources/repos/harbor-framework__harbor.md: adapters/deveval and adapters/autocodebench READMEs; 3 to 5 runs per side; parity is transitive through a Terminal-Bench adapter; authors state 3-4% run-to-run variance

## History
- 2026-11-23 f-b179: verifier b179 (logs 23167, 23168): split from benchmark-ports-matched-originals, whose same-pinned-model claim does not hold for these chains
