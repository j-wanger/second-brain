---
name: Automatic closing of superseded facts was wrong 3 of 3 times
kind: finding
attached_to:
  - {to: memory-fit-for-use, as: evidence+}
---
Automatically closing a person's old single-value relation when a newer one appeared made 3 of 3 closures wrong, now-precision 0.943 to 0.913, because a regex cue read advisory roles as job starts; closures now become proposals a user accepts.

## Sources
- sources/repos/garrytan__gbrain.md: docs/eval/decisions/p3-retrieval-feedback/VERDICTS.md; three seeds on one phrasing set, no model calls

## History
- 2026-11-17 b126: created from the gbrain repo study
