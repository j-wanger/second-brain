---
name: A tool's first launch on a fresh CI runner took 4 to 60 s
kind: finding
attached_to:
  - {to: time-bound-measures-the-platform, as: evidence+}
---
On fresh hosted Windows CI runners, the first compile of one small file took 4 to 60 s and the next two under 1 s; turning antivirus off changed nothing, and maintainers named a cold disk cache.

## Sources
- notes/items/gh-actions-runner-images-issues-14096.md: runner-images issue 14096, closed as not planned; three timed runs per job in the reporter's probe workflow

## History
- 2026-11-16 b44: created from runner-images issue 14096; a timed first launch measured the host's cache, not the code
