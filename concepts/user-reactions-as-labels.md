---
name: A user's next move can label an agent's reply
aliases: [implicit feedback, next-state signal, learn from user reactions]
kind: principle
parent: self-correction-needs-external-signal
hubs:
  - {hub: repeated-mistakes, role: primary}
relations: []
---
Applied to an agent serving users: what a user does after a reply, moving on or complaining, can be that outside signal, an accept or reject label, so the agent learns a preference no one stated without explicit ratings.

## Implementations
- sources/repos/Human-Agent-Society__reef.md: feedback reports are linked by receipt to the recorded interactions they judge, then turned into weight updates or harness edits (unmeasured)

## History
- 2026-11-17 b95: created from the Reef repo study
- 2026-11-17 f-b95: verifier b95 (log 14005): made a child of self-correction-needs-external-signal (the user's next move is the outside signal that picks what the agent learns); statement now says only what it adds; label-free-playbook-gains-vanished attached as evidence- (noisy feedback can pollute what is learned)
