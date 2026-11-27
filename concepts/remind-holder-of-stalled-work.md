---
name: Remind whoever can act next
aliases: [stalled work reminders, overdue item nudges]
kind: pattern
parent: null
theme: harness-engineering
hubs:
  - {hub: missing-information, role: primary}
relations:
  - {to: notify-owner-only-when-needed-or-ended, type: overlaps, why: "shared: interrupt a person only when needed; differs: that one picks which of an unattended agent's events reach its own owner, this one which person a service reminds about stalled work"}
---
Remind whoever can act next on stalled work, using relevant activity, urgency and dependencies, and not people already progressing. Repeated low-value activity should not hide a real stall; in one trial, activity-blind reminders drew most rejections.

## Implementations
- notes/items/arxiv-org-abs-2011-12468.md: Nudge, a pull-request reminder service across thousands of repositories; the paper says it moves nudged work earlier and does not reduce effort (section 9.2)
- notes/items/engineering-fb-com-2022-11-16-culture-meta-code-review-time-improving.md: Meta's NudgeBot nudges only on diffs with no action for 24 hours, once per developer per diff, a model picking whom; time in review fell 6.8% (p=0.049) in a randomised trial

## History
- 2026-11-17 f-b83: created (verifier b83, logs 12722, 12723, 12725): b83's store_gap said no idea covers automated reminders to people about stalled work, which makes the outcome new; filtered-reminders-cut-overdue-time, unfiltered-reminders-drew-negative-verdicts and remind-the-holder-once moved here from notify-owner-only-when-needed-or-ended; placed in missing-information as the closest hub, listed under the proposed hub owner-attention-misspent
- 2026-11-17 f-fix-b87: verifier fix-b87 (log 13446): rejection claim cut back to what was measured (reminders that ignored recent activity drew most rejections); holder identification was measured only together with the activity filter
- 2026-11-22 b176: second independent source notes/items/engineering-fb-com-2022-11-16-culture-meta-code-review-time-improving.md (second-source pass; both verifiers accepted)
- 2026-11-26 harness-engineering closeout: statement and name replaced per the owner's walkthrough answer on harness-engineering/9 (sources/owner/2026-11-26-walkthrough-harness-engineering-9-messages-and-notifications.md); reviewer-accepted wording (review/harness-engineering-9-idea-rewordings-2026-11-26.md); unsigned, so a direct edit
- 2026-11-26 harness-engineering closeout: statement punctuation or length adjusted to meet lint (at most two sentences; body cap), same meaning as the reviewer-accepted draft; for the reviewer's check
