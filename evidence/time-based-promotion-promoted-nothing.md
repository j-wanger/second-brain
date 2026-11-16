---
name: A time-based warn-to-block rule promoted no control
kind: finding
attached_to:
  - {to: exceptions-retire-by-check, as: evidence+}
---
Under a rule to promote a check from warn to block after "a week or two", none of 20 ledgered controls had reached block: 11 were experimental and 9 in test.

## Sources
- notes/items/gh-primefoldtools-andon.md: HOOK_INSTALL.md section 5 and the defect ledger; one project

## History
- 2026-11-16 b38: created from Andon
