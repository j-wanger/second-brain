---
name: A rerun is a measurement; the test still counts as failed
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Re-run a failing test N times and print "failed k out of N+1" beside the failure, while the test still counts as failed, so the rerun measures flakiness instead of turning the result green.

## Sources
- notes/items/gh-nodejs-node-blob-main-test-parallel-parallel-status.md: Node's --measure-flakiness flag; its Actions jobs run it with 9 (read in config)

## History
- 2026-11-16 b46: created from Node's parallel.status
