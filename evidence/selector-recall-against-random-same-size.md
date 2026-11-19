---
name: Replay a test selector's recall against a same-size random pick
kind: technique
attached_to:
  - {to: validate-test-selection-against-full-suite, as: technique}
---
Score a test selector by replaying time-ordered history: its recall of the breakages against a random pick of the same number of tests.

## Sources
- notes/items/research-google-pubs-speculative-testing-at-google-with-transition-prediction.md: the paper's evaluation, proposed for a small selector without the model; about a day of script work (inferred)

## History
- 2026-11-16 b40: created from Google's speculative testing paper
- 2026-11-19 b170: moved from cost-beside-accuracy to validate-test-selection-against-full-suite (consolidation): member of the new idea validate-test-selection-against-full-suite: scores a selector on replayed history, the validation the idea requires
