---
name: A static code verifier flagged half the correct samples
kind: finding
attached_to:
  - {to: run-the-change-to-verify, as: evidence+}
---
A four-analyzer static verifier for generated Python scored 68.7% accuracy on 99 curated samples, catching 76.1% of bugs but flagging 50.0% of correct samples; a test-execution method reported 8.6% false alarms on another dataset.

## Sources
- sources/repos/ShreshthRajan__codex-verify.md: README and paper; interval about 9 points; 70 of 99 samples model-generated and not manually verified; Python only; the authors say baselines from other datasets limit the comparison

## History
- 2026-11-17 b105: created from the codex-verify repo study
