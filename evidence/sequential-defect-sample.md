---
name: Grow a defect-audit sample only when the rate is near the bar
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
For a benchmark over 50 tasks, inspect a stratified random 50; if the observed error rate falls between 15% and 25%, grow the sample to 100. Check smaller benchmarks in full, and stop once the threshold is crossed.

## Sources
- notes/items/epoch-ai-benchmarks-swe-bench-verified-review.md: Epoch AI rubric sampling rule; a credible outside audit is cited instead of redone

## History
- 2026-11-16 b20: created from Epoch AI's SWE-bench Verified review
