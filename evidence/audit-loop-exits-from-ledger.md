---
name: Audit loop exits by replaying the review ledger
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Replay the ledger of a review loop and count rounds that followed an accept, plus verdicts recorded as unread, so an exit signal the loop never reads shows up.

## Sources
- notes/items/arxiv-org-abs-2601-14470.md: the note author's proposal after finding an unread done signal

## History
- 2026-11-16 b11: created from Tokenomics
