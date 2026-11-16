---
name: Known failures list with a stale check
aliases: [known reds, retire_when]
kind: technique
attached_to:
  - {to: exceptions-retire-by-check, as: technique}
---
List each known failing test with reason, since and retire-when. Accept a run only if every failure is listed; an entry that passes again is reported stale and blocks until someone removes it.

## Sources
- notes/items/gh-dagoste-squadra.md: Squadra's known_reds.json and --accept-known

## History
- 2026-11-16 b8: created from Squadra
