---
url: https://cognition.com/blog/devin-sonnet-4-5-lessons-and-challenges
title: "Rebuilding Devin for Claude Sonnet 4.5: Lessons and Challenges"
publisher: "Cognition"
published: "2025-09-29"
fetched: 2026-11-24
source_type: engineering-blog
method: web research wave 1 (review/lenses/web/wave1.json); every quote re-fetched verbatim by an independent checker; heading claim-checked
---
Web source: Rebuilding Devin for Claude Sonnet 4.5: Lessons and Challenges (Cognition, 2025-09-29).

## Items

### 1. finding: A model aware of its own context window took shortcuts and left tasks incomplete when it believed it was near the end; prompts at the start did not fix it, while enabling the 1M beta but capping at 200k did
url: https://cognition.com/blog/devin-sonnet-4-5-lessons-and-challenges
> Sonnet 4.5 is the first model we've seen that is aware of its own context window, and this shapes how it behaves.
> we found the model taking shortcuts or leaving tasks incomplete when it believed it was near the end of its window
> Interestingly, the model consistently underestimates how many tokens it has left
> Even then, we found that prompts at the start of the conversation weren't enough
> we had to add reminders both at the beginning and the end of the prompt to keep it from prematurely wrapping up.
> enabling the 1M token beta but cap usage at 200k
> This gave us a model that thinks it has plenty of runway and behaves normally,
limits: Vendor engineering blog; one model (Claude Sonnet 4.5) in Devin; no numbers for how often shortcuts occurred; observations, not a controlled ablation.
decision: context-engineering/8 (against): Evidence against pushing standing when the stated budget is the context window: perceived nearness to the end causes premature wrap-up; a condition for when the Default changes.
