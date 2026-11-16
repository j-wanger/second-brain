---
name: Count green rate on first attempts, unstable as not green
kind: technique
attached_to:
  - {to: preregister-runs-keep-failures, as: technique}
---
Compute a green rate as successes over builds minus running and aborted ones, count unstable builds as not green, and count first attempts only, so a rerun that turns green does not hide a flake.

## Sources
- notes/items/gh-nodejs-reliability.md: node-core-utils health_build.js; first-attempt counting is the note's proposal, since each resumed attempt is its own build there (inferred)

## History
- 2026-11-16 b22: created from Node.js reliability reports
