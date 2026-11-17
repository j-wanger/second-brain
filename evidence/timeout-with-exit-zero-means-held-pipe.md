---
name: Read a timeout with exit status 0 as a descendant holding the pipe
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
  - {to: descendant-holds-the-handle, as: technique}
---
When a bounded synchronous spawn reports a timeout beside the child's exit status 0, read it as the child having finished while a descendant held its output pipe, and say so in the failure message.

## Sources
- notes/items/devblogs-microsoft-com-oldnewthing-20131018-00-p-2893.md: Node's spawnSync returns ETIMEDOUT beside the child's real exit status; the note would print that reading only after a real occurrence

## History
- 2026-11-17 b77: created from Raymond Chen's post on redirected handles that won't close
- 2026-11-17 f-b77: also attached to descendant-holds-the-handle (verifier b77, log 11832 names it)
