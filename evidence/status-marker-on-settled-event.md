---
name: Mark agent status on the settled event, not the end event
kind: technique
attached_to:
  - {to: answers-code-reads-go-through-typed-tools, as: technique}
---
Write a per-branch status marker from harness events: working on start, waiting on the settled event, cleared on shutdown. Use settled rather than end, since the harness may retry or compact after end; listing markers needs no daemon.

## Sources
- notes/items/gh-max-sixty-worktrunk.md: dev/pi-extension.ts, 60 lines, markers in git config
- sources/repos/max-sixty__worktrunk.md: repo study; Claude Code hooks set working on prompt submit, waiting on stop, notification or tool use, and clear on session end; marker failures never fail the hook

## History
- 2026-11-16 b37: created from worktrunk
