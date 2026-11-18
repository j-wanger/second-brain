---
name: Gate pull requests only on evals stable in recent nightlies
kind: technique
attached_to:
  - {to: check-new-tests-for-flakiness, as: technique}
---
Run evals marked as usually passing only nightly; pull-request checks use only evals that met an 80% aggregate and 60% daily-floor pass rate over the last 6 nightly runs.

## Sources
- sources/repos/google-gemini__gemini-cli.md: evals/test-helper.ts skips USUALLY_PASSES unless RUN_EVALS is set; scripts/get_trustworthy_evals.js selects the PR set; unmeasured

## History
- 2026-11-17 b129: created from the Gemini CLI repo study
