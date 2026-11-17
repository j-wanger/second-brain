---
name: Ration pushes by dwell, cooldown, presence and a final re-read
kind: technique
attached_to:
  - {to: checks-judged-by-action, as: technique}
---
Before pushing an agent's status to a phone, require the state to hold (5 s waiting, 2 s idle), apply a 60 s cooldown per session, stay silent while the user is active, and re-read the state just before sending.

## Sources
- notes/items/gh-agent-of-empires-agent-of-empires.md: src/server/push.rs; approvals and questions skip dwell and suppression

## History
- 2026-11-16 b44: created from Agent of Empires; keeps notifications few enough to be acted on
