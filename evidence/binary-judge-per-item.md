---
name: Ask a judge for True or False per item, not a score
status: dropped
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Have the checking model return True or False for each item, such as each review comment, rather than a score, so no threshold has to be chosen.

## Sources
- notes/items/arxiv-org-abs-2601-01129.md: RovoDev factual check, Section 3.2

## History
- 2026-11-16 b32: created from RovoDev Code Reviewer
- 2026-11-16 f-b32: dropped (verifier b32, log 4305): a binary judge output format does not separate the checker from the maker; no idea covers a judge's output format
