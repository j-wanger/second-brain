---
name: "Record each check run with its own exit status, scope and staleness"
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
  - {to: bind-check-to-hash, as: technique}
---
Keep a ledger of check runs with kind, scope (targeted or full), the check's own exit status and staleness after later edits; runs hidden behind a pipe or '|| true' are unattributed and do not count.

## Sources
- notes/items/arxiv-org-abs-2609-00006.md: Hermes agent/verification_evidence.py, 805 lines, read by the note

## History
- 2026-11-16 b33: created from the Harness Engineering source study
