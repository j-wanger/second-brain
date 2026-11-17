---
name: Kill the agent's process tree through one guarded call
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
---
End a run by killing the agent's whole process tree together, with every signal sent through one guard that refuses pid 0, -1 and 1 and wrapped values.

## Sources
- notes/items/nullprogram-com-blog-2026-10-31.md: Prospero src/reap.cpp; a code comment records an unguarded kill(-1) that killed a desktop session on 2026-10-21
- notes/items/gh-nodejs-node-issues-64406.md: the note keeps a kill helper's invalid-pid check (0, 1, -1 signal nothing) as a safety line, since on POSIX kill(-1, SIGKILL) signals every process the user owns

## History
- 2026-11-16 b24: created from Prospero
- 2026-11-17 b83: Sources line added from Node issue 64406
