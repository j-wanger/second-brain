---
name: "Ration reminders: batched, capped, once per item, skipping busy recipients"
kind: technique
attached_to:
  - {to: checks-judged-by-action, as: technique}
---
Send one batched message a day listing at most three stale items, nudge each person once per item, and skip recipients already busy; the list was cut from ten after complaints, and fewer than 1% opted out.

## Sources
- notes/items/engineering-fb-com-2022-11-16-culture-meta-code-review-time-improving.md: NudgeBot section 5.1; skips reviewers with 40 or more actions in 7 days

## History
- 2026-11-16 b44: created from Meta's code review time post and NudgeBot paper; keeps reminders few enough that people act on them
