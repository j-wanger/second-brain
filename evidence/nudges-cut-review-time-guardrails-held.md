---
name: Nudging stale reviews cut review time while guardrails held
kind: finding
attached_to:
  - {to: obligations-before-prohibitions, as: evidence+}
---
In a 28-day cluster-randomised trial over 330k diffs, nudging stale reviews cut time in review 6.8% (p=0.049), diffs over 3 days 11.89%, and time to first action 9.9%; neither guardrail moved.

## Sources
- notes/items/engineering-fb-com-2022-11-16-culture-meta-code-review-time-improving.md: NudgeBot sections 5.2 and 5.3; 15k test and 16k control developers; 6.8% at p=0.049 is at the edge of significance

## History
- 2026-11-16 b44: created from Meta's code review time post and NudgeBot paper; the goal measures led and guard measures (24-hour review share, eyeball time) checked the gain did not come from less scrutiny
