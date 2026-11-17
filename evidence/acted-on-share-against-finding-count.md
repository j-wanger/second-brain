---
name: Plot acted-on share against findings per review
kind: technique
attached_to:
  - {to: checks-judged-by-action, as: technique}
  - {to: more-findings-dilute-each, as: technique}
---
Label each checker finding as acted on or not, then plot findings per review against the acted-on share, to test on your own runs whether more findings dilute each one.

## Sources
- notes/items/arxiv-org-abs-2604-24450.md: the note's proposal for a brief checker's ledger; one field per finding

## History
- 2026-11-17 b84: created from the reviewer-bot feedback study
- 2026-11-17 f-fix-b87: verifier fix-b87 (log 13456): also attached as technique to more-findings-dilute-each, whose claim it tests
