---
name: Giving skill learning the verifier's failure logs raised the gain
kind: finding
attached_to:
  - {to: feedback-names-the-failure, as: evidence+}
  - {to: induce-routines-from-successes, as: evidence-}
---
Adding verifier feedback (test logs showing why a task failed) to skill learning gave +15.7 points absolute (36.8% relative), against +9 points from trajectories alone.

## Sources
- notes/items/letta-com-blog-skill-learning.md: Letta vendor post, one model, one benchmark; no run count or variance; apparently learned and scored on the same 89 tasks; the post explains the gap as failure modes that success-only skills never record

## History
- 2026-11-16 b32: created from Letta's skill-learning post
- 2026-11-16 f-b32: also attached to induce-routines-from-successes as evidence- (verifier b32, log 4206): skills built with failure information beat success-pattern skills, a measured limit on learning from successes alone
