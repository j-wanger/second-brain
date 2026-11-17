---
name: Most disabled tests stayed off or were deleted
kind: finding
attached_to:
  - {to: exceptions-retire-by-check, as: evidence+}
---
Of 3,017 disabled Java tests, 41% were still disabled at the window's end, 30% re-enabled and 28% deleted; median days were 39 to re-enable, 92 to delete and 793 for those still off.

## Sources
- notes/items/doi-org-10-1145-3468264-3468609.md: ESEC/FSE 2021, RQ2 Tables 5-6; 15 Java systems, 2015 to 2020, unconditional disables only; right-censored, so late disables had little time to return

## History
- 2026-11-17 b82: created from the disabled-tests study (ESEC/FSE 2021)
