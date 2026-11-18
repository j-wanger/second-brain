---
name: Let ambient-triggered runs decline to reply
kind: technique
attached_to:
  - {to: notify-owner-only-when-needed-or-ended, as: technique}
---
Let an automation fired by ambient channel messages reply with a no-reply sentinel when the message needed nothing from it; only automation runs may decline, and a run that produced artifacts always posts.

## Sources
- sources/repos/open-inspect__background-agents.md: packages/slack-bot/src/completion/delivery.ts (unmeasured)

## History
- 2026-11-18 b146: created from the Open-Inspect repo study
