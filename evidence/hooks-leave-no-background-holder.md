---
name: A hook finishes in the foreground and leaves nothing holding its output
kind: technique
attached_to:
  - {to: descendant-holds-the-handle, as: technique}
---
A hook that other tools invoke must finish in the foreground and leave no background process holding its stdout or stderr; otherwise any caller piping it blocks until its timeout, or forever without one.

## Sources
- notes/items/devblogs-microsoft-com-oldnewthing-20131018-00-p-2893.md: the note's design constraint for a pre-push hook; whether an agent's shell tool blocks here is inferred, not checked

## History
- 2026-11-17 b77: created from Raymond Chen's post on redirected handles that won't close
- 2026-11-17 f-b77: moved from limits-outside-the-agent to descendant-holds-the-handle (verifier b77, log 11839)
