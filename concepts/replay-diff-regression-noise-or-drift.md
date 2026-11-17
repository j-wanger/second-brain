---
name: A replay difference may be a regression, noise or a changed world
aliases: [world drift in replay]
kind: principle
parent: null
hubs:
  - {hub: unattributed-results, role: primary}
relations: []
---
When replaying recorded agent runs to catch regressions, tell a true regression apart from run-to-run noise and from an outside fact that changed, such as an exchange rate, before counting a difference as a regression.

## Implementations
- notes/items/gh-lloydjf-ratchet.md: Ratchet replays each contested pair once more with the unchanged parent skill to catch noise, and runs a web search for whether a world fact moved before a difference counts (unmeasured)

## History
- 2026-11-17 f-b68: created (verifier b68, missed items at log 10598): b68's store_gap said no idea covers separating a regression from a changed world fact when replaying recorded runs, which makes the outcome new
