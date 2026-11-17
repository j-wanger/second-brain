---
name: Retrying until a plausible solution raised resolve rate
kind: finding
attached_to:
  - {to: coverage-then-selection, as: evidence+}
---
Retrying from scratch up to six times, alternating two models, until edits applied, lints were clean and pre-existing tests passed resolved 26.3% of 300 problems; the first attempt alone resolved 20.3%.

## Sources
- sources/repos/Aider-AI__aider.md: 2024-05-22 SWE Bench Lite post; pass@1 without hints; held-out acceptance tests used only for scoring; the per-model split is not a fair comparison because one model always went first

## History
- 2026-11-17 b87: created from the aider repo note
