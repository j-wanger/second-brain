---
name: Shape a sign-off queue for the reviewer's state
aliases: [reviewer fatigue, decision order bias, approval streaks, review session length]
kind: principle
parent: null
theme: review-surface
hubs:
  - {hub: unchecked-verdicts, role: primary}
relations:
  - {to: vary-what-should-not-matter-to-a-judge, type: overlaps, why: "shared: a verdict moves with things unrelated to the case; differs: that one tests model judges, this one shapes the order and length of a human reviewer's queue"}
  - {to: review-only-the-anomalies, type: overlaps, why: "shared: a human review gate weakens under volume; differs: that one cuts how many patterned changes reach review, this one shapes the session and order of what does"}
---
Shape a human sign-off queue for the reviewer's state, watching time on task and runs of similar items or approvals, since a reviewer's verdicts drift with time on task and with the decisions just made.

## Implementations
- sources/web/nber-org-papers-w22026.md: asylum judges, loan officers and umpires decide cases in sequence, and the bias is strongest after streaks and for similar or close-in-time cases, the conditions a queue's order controls

## Notes
- Two field sources are outside software (clinicians; judges, loan officers, umpires); the agent-PR source shows drift across weeks of reviews, not within a session, and does not exclude agents improving.
- The queue rules are inferred from where the drift was strongest; no source tested a reshaped queue.

## History
- 2026-11-24 b187: created in the b187 promotion pass from three independent sources (JAMA Intern Med, NBER w22026, the agent-PR reviewer habituation study); closes holds log 23501 and 23502; attaches reviewers-habituate-to-agent-prs and rotate-and-audit-approval-streaks, kept where they were. Theme review-surface (owner's new theme) is not yet in the lint's theme list, so verification stands in.
