---
name: Shuffle tests from one printed seed passed to every child
kind: technique
attached_to:
  - {to: reproduce-flake-before-fixing, as: technique}
---
Draw a seed when none is given, print it in the run summary, and pass the same seed flag to every per-file child process, so a failing shuffled order replays exactly.

## Sources
- notes/items/gh-nodejs-node-pull-61747.md: node:test's --test-randomize and --test-random-seed; a dependency-free version is estimated at about 25 lines (Mulberry32, Fisher-Yates, one seed line, not built); with concurrency above 1 only start order is seeded (inferred)

## History
- 2026-11-17 b78: created from Node PR 61747
