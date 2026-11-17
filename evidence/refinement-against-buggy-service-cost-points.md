---
name: Refining tests against a possibly buggy service cost points
kind: finding
attached_to:
  - {to: checker-sees-intent-not-code, as: evidence+}
---
In one REST test benchmark, refinement that runs a test against a possibly buggy service and shows the model the output cost 6 to 20 points on vague requirements: the model copied the buggy output into expected values.

## Sources
- sources/repos/SohailTSM__Requirements-as-the-Oracle.md: decision log, reporting RESTestBench's refinement; the authors add that its prompts encourage copying; second-hand

## History
- 2026-11-17 b105: created from the Requirements-as-the-Oracle repo study
