---
name: Each defect entry carries a verdict and a control with a review-by date
kind: technique
attached_to:
  - {to: exceptions-retire-by-check, as: technique}
---
Keep a defect ledger where each entry has a verdict (confirmed, needs validation, rejected, with where the evidence is) and a control (id, status, review-by date); a lapsed review-by date fails the suite. Retire entries, never delete them.

## Sources
- notes/items/gh-primefoldtools-andon.md: DEFECT_LEDGER.md and scripts/check_ledger.py; the note warns a date that fails main's suite can turn main red with no commit (inferred)

## History
- 2026-11-16 b38: created from Andon
