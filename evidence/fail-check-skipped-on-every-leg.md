---
name: Fail when one check is skipped on every platform leg
kind: technique
attached_to:
  - {to: exceptions-retire-by-check, as: technique}
---
Join the skip records from every platform leg and fail when one check is skipped on all of them, which catches a platform-skip reason that has gone false.

## Sources
- notes/items/doi-org-10-1145-3468264-3468609.md: proposed by the note; not built, no recorded case

## History
- 2026-11-17 b82: created from the disabled-tests study (ESEC/FSE 2021)
