---
name: Swapping the framework changed fewer outcomes than swapping the model
kind: finding
attached_to:
  - {to: record-harness-version, as: evidence+}
---
The same model across frameworks agreed on 85-93% of tasks; the same framework across models agreed on only 47-88%. With one run per agent per task, the disagreement cannot be separated from run-to-run noise.

## Sources
- notes/items/arxiv-org-abs-2604-02547.md: section 4.3; observational leaderboard data, one run per agent per task

## History
- 2026-11-16 b17: created from Beyond Resolution Rates
- 2026-11-16 f-b17: statement no longer says the framework alone changed some outcomes (verifier b17: one run per cell cannot separate that from run noise); one-run limit stated
