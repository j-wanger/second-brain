---
name: Remind only the party holding a stalled item, once, and not while it moves
kind: technique
attached_to:
  - {to: remind-holder-of-stalled-work, as: technique}
---
Send nothing if the item saw any activity (commits, comments, votes) in the last 24 hours. Otherwise name its holder from its state and open threads, preferring the author when both owe an action, and mention them once per item.

## Sources
- notes/items/arxiv-org-abs-2011-12468.md: Nudge, sections 6.1-6.2 and 7.3-7.4; a hand study of 200 pull requests open 14 days or more found 130 waiting on the author and 70 on a reviewer; bots excluded by name

## History
- 2026-11-17 b83: created from the Nudge paper
- 2026-11-17 f-b83: moved from notify-owner-only-when-needed-or-ended to the new idea remind-holder-of-stalled-work (verifier b83, log 12725)
