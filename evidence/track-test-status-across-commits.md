---
name: Find disabled tests by tracking each test's status across commits
kind: technique
attached_to:
  - {to: exceptions-retire-by-check, as: technique}
---
Give each test a status per commit, counting every way to disable it (ignore annotation, enabled=false, removing the test annotation, commenting it out), and pair renamed tests across commits so a rename is not read as a deletion.

## Sources
- notes/items/doi-org-10-1145-3468264-3468609.md: Sec 3.1-3.3 and the released ChangeHandler.java (statuses ACT, CO, DEL, NEW, NEW_CO); Java-only and heavy

## History
- 2026-11-17 b82: created from the disabled-tests study (ESEC/FSE 2021)
