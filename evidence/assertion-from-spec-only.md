---
name: Write the assertion from the task text alone, reusing the inputs
kind: technique
attached_to:
  - {to: checker-sees-intent-not-code, as: technique}
---
Keep the inputs of a test and have a model write only its assertion from the natural-language task description, with the code under test left out of the prompt.

## Sources
- notes/items/arxiv-org-abs-2609-09315.md: Sec. IV-E, RQ3; the oracle writer got only inputs known to trigger a fault, so results are an upper bound

## History
- 2026-11-16 b27: created from the traditional test criteria study
