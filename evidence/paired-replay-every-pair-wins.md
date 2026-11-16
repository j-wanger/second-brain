---
name: Replay baseline and candidate from one pinned commit; every pair must win
kind: technique
attached_to:
  - {to: select-changes-with-the-deployed-agent, as: technique}
---
Replay baseline and candidate from the same pinned commit, task, model route and check commands, alternating arm order; adopt only if every pair (2 to 5, default 2) wins, and stop once one pair shows no gain.

## Sources
- notes/items/gh-icyaaaww-dsh-soul.md: src/evolve.js and src/validation.js; two pairs is a noisy sample and the authors state no proof of gains on real models or unseen tasks

## History
- 2026-11-16 b21: created from dsh-soul
