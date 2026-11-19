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
- 2026-11-19 b169: moved from check-the-scoring-instrument to measure-checker-on-a-panel (consolidation): a sampling rule for auditing a benchmark's tasks and tests for defects, beside task-audit siblings here
- 2026-11-19 f-b169: verifier b169 (log 22717): restored to check-the-scoring-instrument (technique) beside its sibling benchmark-validity-rubric from the same review: it is that rubric's sampling rule, and a task audit is not a valid/wrong-candidate panel
