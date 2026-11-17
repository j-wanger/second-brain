---
name: Every stop trigger goes through one escalating kill
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Route every stop trigger (kill call, timeout, cancel, output cap, parent exit) through one kill helper that waits a delay (default 5 s), sends SIGKILL, cancels it once the child exits, and keeps the first cause as the termination reason.

## Sources
- notes/items/gh-sindresorhus-execa-blob-main-docs-termination-md.md: execa's killOnTimeout and terminationReason ??= in timeout.js, cancel.js, the output-cap catch and cleanup.js; on Windows SIGTERM and SIGKILL both end the child at once, so there is no escalation (read in code, unmeasured)

## History
- 2026-11-17 b83: created from execa's termination docs
