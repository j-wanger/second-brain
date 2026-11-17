---
name: Discard the warm-up window after a change
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
---
When measuring a change's effect, discard the first days after it starts, so a transient effect such as a queue draining is not credited to the change.

## Sources
- notes/items/engineering-fb-com-2022-11-16-culture-meta-code-review-time-improving.md: the trial dropped its first 7 days

## History
- 2026-11-16 b44: created from Meta's code review time post and NudgeBot paper; keeps a transient from being credited to the ingredient
