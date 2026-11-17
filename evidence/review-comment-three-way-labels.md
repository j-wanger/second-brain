---
name: Label each review comment as bug hit, valid suggestion or noise
kind: technique
attached_to:
  - {to: checks-judged-by-action, as: technique}
---
Label every review comment as a bug hit, a valid suggestion or noise, and report usefulness ((hits + valid) over all comments) and signal-to-noise ((hits + valid) over noise) beside recall.

## Sources
- notes/items/arxiv-org-abs-2603-11078.md: CR-Bench evaluator, Section 5; the labeller is a model judge with no reported agreement check

## History
- 2026-11-17 b74: created from CR-Bench
