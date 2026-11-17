---
name: Unfiltered reminders drew mostly negative verdicts
kind: finding
attached_to:
  - {to: remind-holder-of-stalled-work, as: evidence+}
---
Prediction-only pull-request reminders drew 53% negative explicit verdicts; adding activity detection and holder identification raised positive verdicts to about 80%. In an early version, 86 of 119 negatively resolved reminders ignored recent activity.

## Sources
- notes/items/arxiv-org-abs-2011-12468.md: Nudge, sections 7.3 and 8.3; no significance test; a later rollout without a control arm gave 71.5% positive

## History
- 2026-11-17 b83: created from the Nudge paper
- 2026-11-17 f-b83: moved from notify-owner-only-when-needed-or-ended to the new idea remind-holder-of-stalled-work (verifier b83, log 12723)
