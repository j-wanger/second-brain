---
name: Map each cleanup failure code to its cause
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Group failed deletes by error code, since each points at a different cause and remedy: EBUSY after the test exits points at a surviving child, EPERM at a read-only file, ENOTEMPTY at delete-pending entries.

## Sources
- notes/items/gh-isaacs-rimraf.md: rimraf sends EPERM to a chmod-and-retry-once remedy and ENOTEMPTY to move-remove, never to the busy retry
- notes/items/devblogs-microsoft-com-oldnewthing-20131018-00-p-2893.md: the note: a Windows-only EBUSY or hang shares the shape of a descendant outliving its parent and holding a kernel object, so ask which descendant is alive before widening a retry window
- notes/items/gh-vitest-dev-vitest-issues-11901.md: a limit: counting codes per branch diagnosed a 3-in-10 flake, but EPERM came from a rename refused over open files and ENOTEMPTY from a peer writing into the recreated folder, so the code-to-cause map depends on operation and concurrency

## History
- 2026-11-16 b37: created from rimraf
- 2026-11-17 b78: Sources line from Vitest issue 11901
- 2026-11-17 b77: Sources line from Raymond Chen on redirected handles
- 2026-11-17 m-b75: merge repair; lines the union merge left inside duplicated History sections moved back under their section, History joined; content unchanged
- 2026-11-17 f-b78: Vitest Sources line restated as a limit (verifier b78, log 11903): its EPERM and ENOTEMPTY causes differ from the statement's map
