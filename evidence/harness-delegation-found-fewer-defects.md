---
name: A cheap fixed harness found fewer planted defects than an agent driving tools
kind: finding
attached_to:
  - {to: dont-prescribe-the-investigation, as: evidence+}
---
Delegating whole-app verification to a fixed platform harness cost about $0.15 per run against $1.41 and $0.99 for an agent driving the tools itself, but found 2, 4 and 2 of 23 planted defects against 9 and 3.

## Sources
- sources/repos/reticlehq__reticle.md: bench/harness-vs-agent/README.md; one fixture; agent arm two runs, harness three; harness decisions billed elsewhere; large run-to-run spread

## History
- 2026-11-18 b152: created from the Reticle repo study
