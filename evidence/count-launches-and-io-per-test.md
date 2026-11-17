---
name: Diagnose a Windows timeout by counting launches and I/O per test
kind: technique
attached_to:
  - {to: time-bound-measures-the-platform, as: technique}
---
For a Windows cold-start or timeout problem, count process starts and I/O operations per test, interleave paired runs, and report medians with an interval. A timeout is a wall-time event, and CPU time hides filter cost.

## Sources
- notes/items/gh-nodejs-node-issues-66584.md: the note's method for a later cold-start investigation, drawn from the issue's measurement (unmeasured as a method)

## History
- 2026-11-17 b78: created from Node issue 66584
