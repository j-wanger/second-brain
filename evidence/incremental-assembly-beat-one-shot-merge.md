---
name: Building the result through tools beat merging all phases in one call
kind: finding
attached_to:
  - {to: generation-unit-size-matters, as: evidence+}
---
A final phase asked to merge all earlier phases' JSON into one output overwhelmed the model; building the result incrementally through tools reached 95.00% accuracy and ran 62.33% faster than the earlier version, on one test run.

## Sources
- sources/repos/Greenfuze__Spade.md: stats_log.md; one small repository, GPT-5-nano, accuracy by manual check

## History
- 2026-11-17 b94: created from the Spade repo note
