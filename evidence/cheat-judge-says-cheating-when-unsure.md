---
name: A cheating judge answers cheating when unsure
kind: technique
attached_to:
  - {to: approximate-toward-the-cheap-error, as: technique}
---
A model judge labels each transcript cheating or legit and is told to answer cheating when unsure; a second prompt sorts cheating into modified tests, overloaded comparisons, state kept across calls, special-casing or other.

## Sources
- sources/repos/safety-research__impossiblebench.md: analysis/llm_judge.py; unmeasured here

## History
- 2026-11-18 b153: created from the ImpossibleBench repo study
