---
name: Detect a stale parent ID by comparing creation times
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
---
A recorded parent process ID is a snapshot from the child's creation; if the process now holding that ID was created after the child, it is not the parent.

## Sources
- notes/items/devblogs-microsoft-com-oldnewthing-20110107-00-p-11803.md: Chen's 2015 follow-up; it only detects, needs query rights, and Chen prefers holding a handle or a job object; only creation time is safe as identity

## History
- 2026-11-17 b77: created from Raymond Chen's post on process ID reuse
