---
name: Reproduce a flaky failure before fixing it
aliases: [no unreproduced flake fix, stress reproduction]
kind: process
parent: null
io: {input: a flaky test failure, operation: repeat it under stress until it fails, then fix and repeat again, output: a fix shown to stop the failure}
hubs:
  - {hub: repeated-mistakes, role: primary}
relations: []
status: dropped
demoted_to: reproduce-flake-before-fixing
---
Reproduce a flaky failure, for example by repeating it under stress, before fixing it. Never close a flake that was not reproduced; keep its issue open after the fix until it stops recurring.

## Implementations
- notes/items/gh-kubernetes-community-blob-main-contributors-devel-sig-testing-flaky-tests-md.md: owners spend an hour to half a day reproducing an assigned flake, never close an unreproduced one, and close only after three months with no recurrence (unmeasured)
- notes/items/gh-nodejs-node-pull-63361.md: a Node watch-mode deflake was validated only by 'Both tests pass locally', with no stress run, and its open issue stayed open; the note wants a slowed or repeated run on the failing system (the case to avoid)
- notes/items/gh-nodejs-node-pull-61747.md: shuffle test order to expose tests that pass only through declaration order or shared state, keeping every failing order replayable from a printed seed (unmeasured)

## History
- 2026-11-16 f-fix-b47: created (verifier fix-b47, log 7605): the f-b46 drop's store_gap said no idea covers reproducing a flaky failure before fixing it, which makes it new; stress-repeat-with-per-run-timeout restored and attached here; checked against reproduce-flake-under-load, a technique under small-gaps-need-intervals
- 2026-11-17 f-b68: refined with Node PR 63361 (verifier b68, log 10637), moved from prove-flake-fix-with-forcing-delay; statement unchanged
- 2026-11-17 b78: refined with Node PR 61747; seed-children-from-one-printed-seed (technique) attached; statement unchanged
- 2026-11-18 c: demoted to technique reproduce-flake-before-fixing on fix-the-flaky-head: "Reproduce a flaky failure ... before fixing it" is generic test practice with no agent angle; it is a step in carrying out fix-the-flaky-head's "fix the top ones", and its five attached evidence items keep it from a drop.
