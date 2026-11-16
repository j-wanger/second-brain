---
name: Test "no worse than" with an exact sign-flip test over task clusters
aliases: [margin-shifted sign-flip]
kind: technique
attached_to:
  - {to: small-gaps-need-intervals, as: technique}
---
For a "no worse than" claim on few tasks, shift the paired differences by the margin and run an exact sign-flip test over task clusters. A task-clustered bootstrap bound falsely passed such claims on few tasks.

## Sources
- notes/items/gh-garrytan-g-harness-evals.md: a 37-line test adopted after the bootstrap bound falsely passed; no count of false passes given

## History
- 2026-11-16 b9: created from g-harness-evals
