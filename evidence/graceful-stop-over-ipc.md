---
name: Stop a child gracefully over IPC where signals give no grace
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Where signals end a child at once, as on Windows, stop it gracefully by sending an abort over IPC so it cleans up, and keep the forced kill behind it.

## Sources
- notes/items/gh-sindresorhus-execa-blob-main-docs-termination-md.md: execa's gracefulCancel (graceful.js, ipc/graceful.js); Node children only (unmeasured)

## History
- 2026-11-17 b83: created from execa's termination docs
