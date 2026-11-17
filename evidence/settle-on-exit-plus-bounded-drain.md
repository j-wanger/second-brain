---
name: Settle a child on exit plus a bounded drain, not end of file
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
  - {to: descendant-holds-the-handle, as: technique}
---
A runner reading a child's or container's output through pipes settles on process exit plus a bounded drain, since end of file arrives only after every write handle closes and a stray descendant can hold one.

## Sources
- notes/items/devblogs-microsoft-com-oldnewthing-20131018-00-p-2893.md: the note's inference from Chen's post; Node's spawnSync closes the parent's pipe ends on timeout so a held pipe cannot hang it
- notes/items/devblogs-microsoft-com-oldnewthing-20131018-00-p-2893.md: in Node's async spawn, exit fires when the child ends but close waits for every stdio stream, so a descendant holding a pipe delays close with no limit, on POSIX too

## History
- 2026-11-17 b77: created from Raymond Chen's post on redirected handles that won't close
- 2026-11-17 f-b77: also attached to descendant-holds-the-handle (verifier b77, log 11832 names it)
