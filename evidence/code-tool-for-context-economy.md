---
name: Build a code tool for context economy
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
A code tool keeps a persistent Python process per directory, clips responses at 16 KB, offers outline and slice reads, and an exact-once edit that fails on zero or several matches and returns a diff preview.

## Sources
- sources/repos/hyang0129__onlycodes.md: exec_server/codebox.py and exec-server.js (unmeasured)

## History
- 2026-11-17 b131: created from the onlycodes repo study
