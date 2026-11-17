---
name: A rerun of a property-test pipeline beat its baseline on mutation score
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
In a rerun after implementation changes, an adversarially hardened property-test pipeline scored 80.15% overall mutation score against 71.61% for a baseline (82.80% vs 72.14% on functions both passed); one library went 52.00% vs 23.00%.

## Sources
- sources/repos/T90REAL__PROBE.md: old_experiment_data README; not the paper's data; mutants from mutmut 3.4.0; the baseline, model, trials and seeds are not described in the repo

## History
- 2026-11-17 b105: created from the PROBE repo study
