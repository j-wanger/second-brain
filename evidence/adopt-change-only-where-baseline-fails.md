---
name: Adopt a prompt change only where the baseline fails and the candidate passes
kind: technique
attached_to:
  - {to: select-changes-with-the-deployed-agent, as: technique}
  - {to: preregister-runs-keep-failures, as: technique}
---
Hash the plan before running; require at least 2 trials, a target case and a regression case. Call the change supported only if a target fails on baseline and passes on candidate in every trial, with no candidate failure.

## Sources
- sources/repos/jisuzzzz__haechi.md: tools/eval-report.mjs; a plan hash that differs from the pre-run record is refused, and gaps make the verdict inconclusive

## History
- 2026-11-17 b134: created from the haechi repo study
