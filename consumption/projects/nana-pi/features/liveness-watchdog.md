---
type: feature
name: "A CPU watchdog and a detached watcher end stalled children and clean up lanes"
project: nana-pi
status: built
implemented_in: ["packages/nana-pack/bin/pi-watchdog.mjs", "packages/nana-pack/lib/lane-watcher.mjs", "packages/nana-pack/lib/lane-watcher-child.mjs", "packages/nana-pack/lib/process-tree.mjs", "packages/nana-pack/lib/lane-lock.mjs"]
governed_by:
  - {concept: stall-detector-outside-the-loop, status: partial, how: "The parent samples the child's CPU time and kills an attempt flat for --stall-secs, but Claude Code builders run with stall seconds set to infinity, so only the lane ceiling bounds them.", check: "packages/nana-pack/tests/watchdog-cpu.test.mjs"}
  - {concept: descendant-holds-the-handle, status: met, how: "pi is started detached and the whole process group or tree is killed on a stall or signal; the lane watcher ends a POSIX builder group before cleanup.", check: "packages/nana-pack/tests/process-tree.test.mjs"}
  - {concept: judge-liveness-by-process-identity, status: partial, how: "The watcher checks the builder leader's start time before releasing, but the lane lock itself is released by a bare pid match.", check: "packages/nana-pack/tests/lane-watcher.test.mjs"}
  - {concept: retry-only-on-the-cause, status: met, how: "Only a stall (flat CPU) or a failed accept predicate triggers a retry, reviews get two re-attempts on an immutable checkout and workers none.", check: "packages/nana-pack/tests/watchdog-exit.test.mjs"}
  - {concept: isolate-the-retry, status: met, how: "Each attempt runs in a fresh pi session with its own temporary capture folder, so a hung attempt cannot spoil the next one's output.", check: "packages/nana-pack/tests/watchdog-exit.test.mjs"}
---
pi-watchdog kills and retries attempts whose CPU time stays flat and cleans up child trees; a detached lane watcher ends a dead worker's builder group, appends its end record and releases the lane lock.

## Gaps
- stall-detector-outside-the-loop: no stall detection for Claude Code builders.
- judge-liveness-by-process-identity: lane lock ownership is a bare pid.

## History
- 2026-11-18: created from the nana-pi capability model
