---
name: A user's next move can label an agent's reply
aliases: [implicit feedback, next-state signal, learn from user reactions]
kind: principle
parent: null
hubs:
  - {hub: repeated-mistakes, role: primary}
relations: []
---
What a user does after an agent's reply, moving on or complaining, can serve as an accept or reject label, so an agent can learn a preference no one stated without explicit ratings.

## Implementations
- sources/repos/Human-Agent-Society__reef.md: feedback reports are linked by receipt to the recorded interactions they judge, then turned into weight updates or harness edits (unmeasured)

## History
- 2026-11-17 b95: created from the Reef repo study
