---
name: Build the regression set from passing tests minus those the fix may break
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
Run the whole suite on the original code and keep the passing tests as the regression set; ask the model which of them the fix should legitimately break, and remove those.

## Sources
- notes/items/gh-openautocoder-agentless.md: run_regression_tests.py and select_regression_tests.py; does not use the benchmark's own pass-to-pass list

## History
- 2026-11-16 b57: created from the Agentless repo study
- 2026-11-17 b100: Sources line from the Agentless repo study (sources/repos)
- 2026-11-17 f-b100: Sources line from the Agentless repo study (sources/repos) removed (verifier b100, log 14498): the b57 line already cites select_regression_tests.py from the same repository; one design counted once (precedent: verifier b92); statement unchanged
