---
name: A linked issue being fixed did not bring disabled tests back
kind: finding
attached_to:
  - {to: exceptions-retire-by-check, as: evidence+}
---
Of 141 still-disabled tests sampled, 68% stayed off after their linked issue was fixed, and 22% never had an issue: an exit condition nobody checks does not retire the entry.

## Sources
- notes/items/doi-org-10-1145-3468264-3468609.md: Sec 6.2; the second clause is the note's reading

## History
- 2026-11-17 b82: created from the disabled-tests study (ESEC/FSE 2021)
