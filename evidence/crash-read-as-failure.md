---
name: A context-limit crash was recorded as a plain failure
kind: finding
attached_to:
  - {to: grader-surfaces-uncertainty, as: evidence+}
---
Both traces of one audited task ended in context-limit API errors, yet the coordinator recorded zero successes across three grading rounds, so a crash and a genuine failure read the same in the ledger.

## Sources
- notes/items/neurips-cc-virtual-2026-168270.md: one task; abstract only, full text not read

## History
- 2026-11-16 b24: created from the fresh-flags audit
