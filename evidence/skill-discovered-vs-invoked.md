---
name: Split a skill miss into not discovered and discovered but not invoked
kind: technique
attached_to:
  - {to: separate-retrieval-from-use, as: technique}
---
Snapshot which skills were discovered at run start. When a skill-fired check fails, report either not discovered (a packaging fault) or discovered but never invoked (suspect the trigger description), since each needs a different fix.

## Sources
- sources/repos/jameskomo__config-drift-checker.md: tools/eval-diff.mjs (unmeasured)

## History
- 2026-11-17 b133: created from the config-drift-checker repo study
