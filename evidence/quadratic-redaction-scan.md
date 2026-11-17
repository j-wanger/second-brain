---
name: Reused secret regexes made a guard's input scan quadratic
kind: finding
attached_to:
  - {to: bound-guard-cost-on-hostile-input, as: evidence+}
---
Reusing secret-detector regexes as a transform over a guard's whole model input was quadratic: one crafted command took 1,267 ms; compiled to a linear scan form it took 13 ms, and a test now pins that cost.

## Sources
- sources/repos/FailproofAI__failproofai.md: one adversarial input at the current caps; machine and runs not stated

## History
- 2026-11-17 b93: created from the failproofai repo study
