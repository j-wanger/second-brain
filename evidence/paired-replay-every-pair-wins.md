---
name: "One tool replays baseline and candidate from one pinned commit and requires every pair to win"
kind: technique
attached_to:
  - {to: select-changes-with-the-deployed-agent, as: technique}
---
One tool replays baseline and candidate under the same pinned commit, task, model and checks, alternating arm order, and adopts only if every pair (2 to 5, default 2) wins; that rule is its choice, not a general requirement.

## Sources
- notes/items/gh-icyaaaww-dsh-soul.md: src/evolve.js and src/validation.js; two pairs is a noisy sample and the authors state no proof of gains on real models or unseen tasks

## History
- 2026-11-16 b21: created from dsh-soul
- 2026-11-27 improving-the-harness closeout: statement and display name revised per improving-the-harness/5 (sources/owner/2026-11-27-walkthrough-improving-the-harness-5-acceptance.md; review/improving-the-harness-5-idea-rewordings-2026-11-27.md); Atlas recording at the improving-the-harness theme closeout.
