---
name: Learn the token estimate's weight from reported usage
kind: technique
attached_to:
  - {to: calibrate-token-estimates-on-gated-content, as: technique}
---
Scale a characters-per-token heuristic by a weight learned from the API's reported usage, overhead subtracted: an EMA at rate 0.2, steps capped at 0.15, weight clamped to 0.5-2.0. Optional exact counts flag deviations above 20%.

## Sources
- sources/repos/google-gemini__gemini-cli.md: adaptiveTokenCalculator.ts and tokenCalibration.ts; unmeasured

## History
- 2026-11-17 b129: created from the Gemini CLI repo study
