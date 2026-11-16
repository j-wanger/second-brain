---
name: Kill a child's process tree while the child still lives
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Stop a child by killing its whole process tree first and the direct child only if that fails, since killing the child first orphans descendants. Never tree-kill by pid after the child exited, since the pid can be reused.

## Sources
- notes/items/gh-sindresorhus-execa-blob-main-docs-windows-md.md: execa's kill-descendants.js and isAbandoned; taskkill resolved by absolute path; its docs call tree kill best effort (setsid escapes a group, exit hooks skip a parent killed outright), and on Windows SIGTERM ends the child at once

## History
- 2026-11-16 b23: created from execa's Windows docs
