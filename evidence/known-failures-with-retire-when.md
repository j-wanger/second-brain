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
- notes/items/abseil-io-resources-swe-book-html-ch23-html.md: a failing test tagged with a bug is suppressed, and the suite prompts cleanup when it keeps passing
- notes/items/gh-vercel-labs-durable-harness.md: each known gap is a strict expected-failure entry with owner and reason; fixing it fails the test until the entry is deleted

## History
- 2026-11-16 b8: created from Squadra
- 2026-11-16 b32: Sources line added, from the Google SWE book ch. 23
- 2026-11-17 b69: attached vercel-labs/durable-harness
