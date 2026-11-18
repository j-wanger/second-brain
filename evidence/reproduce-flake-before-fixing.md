---
name: "Reproduce a flaky failure before fixing it"
kind: technique
attached_to:
  - {to: fix-the-flaky-head, as: technique}
---
Reproduce a flaky failure, for example by repeating it under stress, before fixing it. Never close a flake that was not reproduced; keep its issue open after the fix until it stops recurring.

## Sources
- notes/items/gh-kubernetes-community-blob-main-contributors-devel-sig-testing-flaky-tests-md.md: owners spend an hour to half a day reproducing an assigned flake, never close an unreproduced one, and close only after three months with no recurrence (unmeasured)
- notes/items/gh-nodejs-node-pull-63361.md: a Node watch-mode deflake was validated only by 'Both tests pass locally', with no stress run, and its open issue stayed open; the note wants a slowed or repeated run on the failing system (the case to avoid)
- notes/items/gh-nodejs-node-pull-61747.md: shuffle test order to expose tests that pass only through declaration order or shared state, keeping every failing order replayable from a printed seed (unmeasured)

## History
- 2026-11-18 c: demoted from idea reproduce-flake-before-fixing: "Reproduce a flaky failure ... before fixing it" is generic test practice with no agent angle; it is a step in carrying out fix-the-flaky-head's "fix the top ones", and its five attached evidence items keep it from a drop.
