---
name: Models predicting review duration were too inaccurate to use
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
A model predicting code review completion time had an average error of 32.6 hours, and a second firm failed to model time in review, so it used one fixed rule: a diff with no action for 24 hours is stale.

## Sources
- notes/items/engineering-fb-com-2022-11-16-culture-meta-code-review-time-improving.md: NudgeBot paper sections 3 and 7, reporting Microsoft's Nudge model; the cut-off roughly matches the P75 boundary

## History
- 2026-11-16 b44: created from Meta's code review time post and NudgeBot paper; a fixed rule replaced a prediction model that did not work
