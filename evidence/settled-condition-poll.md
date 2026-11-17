---
name: A condition poll re-arms after each check and stops once settled
kind: technique
attached_to:
  - {to: wait-on-the-condition-not-time, as: technique}
---
Poll a condition that throws until ready: arm the next check only after the last one finishes, return its value, and on timeout attach the last failure as cause. Mark the wait settled so no check re-arms after the deadline.

## Sources
- notes/items/gh-nodejs-node-pull-56595.md: node:test waitFor; without a settled flag a probe rejected at 1005 ms yet the check ran 12 times by 4 s and the file never exited; the note adds an early stop when the child exits

## History
- 2026-11-17 b71: created from the node:test waitFor pull request
