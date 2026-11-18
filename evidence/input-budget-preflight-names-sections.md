---
name: An over-budget prompt fails before the call, naming its largest sections
kind: technique
attached_to:
  - {to: feedback-names-the-failure, as: technique}
---
Before any model call, reject a prompt over the role's input limit as a non-retryable error naming the prompt size, the limit and the three largest sections, so it burns no retries and the operator knows what to shrink.

## Sources
- sources/repos/navels__neal.md: providers/input-budget.ts; unmeasured

## History
- 2026-11-18 b143: created from the neal repo study
