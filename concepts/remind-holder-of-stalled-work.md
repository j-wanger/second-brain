---
name: Remind only the holder of stalled work, and only while nothing moves
aliases: [stalled work reminders, overdue item nudges]
kind: pattern
parent: null
hubs:
  - {hub: missing-information, role: primary}
relations:
  - {to: notify-owner-only-when-needed-or-ended, type: overlaps, why: "shared: interrupt a person only when needed; differs: that one picks which of an unattended agent's events reach its own owner, this one which person a service reminds about stalled work"}
---
Remind people about stalled work only when nothing on it has moved recently, and only the party who must act next. Reminders that ignore recent activity or reach the wrong person draw rejection.

## Implementations
- notes/items/arxiv-org-abs-2011-12468.md: Nudge, a pull-request reminder service across thousands of repositories; the paper says it moves nudged work earlier and does not reduce effort (section 9.2)

## History
- 2026-11-17 f-b83: created (verifier b83, logs 12722, 12723, 12725): b83's store_gap said no idea covers automated reminders to people about stalled work, which makes the outcome new; filtered-reminders-cut-overdue-time, unfiltered-reminders-drew-negative-verdicts and remind-the-holder-once moved here from notify-owner-only-when-needed-or-ended; placed in missing-information as the closest hub, listed under the proposed hub owner-attention-misspent
