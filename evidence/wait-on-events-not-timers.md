---
name: "Tests wait on events and count calls instead of sleeping"
status: dropped
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Make tests wait on the event they need and check exact call counts at exit, leaving hangs to a runner timeout. Keep timers only where a test is about timing; a scaled fallback timeout is the exception.

## Sources
- notes/items/gh-nodejs-node-blob-main-test-common-index-js.md: Node's test writing guide and mustCall; platformTimeout is the fallback
- notes/items/gh-nodejs-node-blob-main-test-common-index-js.md: scaling timeouts helps only hang guards; a fixed wait proving nothing happened still races

## History
- 2026-11-16 b28: created, from Node's test/common
- 2026-11-16 b28: Sources line added, second line from Node's test/common (limit of scaling)
- 2026-11-16 f-b28: marked dropped (verifier b28, log 3636): waiting on events instead of timers is test design, not a way to carry out retry-only-on-the-cause; no idea covers removing a flake's cause in the test itself (store_gap), and one test-writing guide is not enough to found one
