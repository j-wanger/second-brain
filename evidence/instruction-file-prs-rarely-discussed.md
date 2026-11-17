---
name: Changes to agent instruction files were rarely discussed in review
kind: finding
attached_to:
  - {to: review-instruction-file-edits, as: evidence+}
---
In the top-100 starred repositories with a root agent instruction file, 383 pull requests touching those files gave 17 with real discussion, and only 2 discussed a smell.

## Sources
- notes/items/arxiv-org-abs-2606-15828.md: PR mining (Sec. III-B/C), January 2026; no new smells came from it

## History
- 2026-11-16 b59: created from the AGENTS.md smells paper
- 2026-11-16 f-b59: dropped (verifier b59, log 9039): how little instruction-file changes are discussed says nothing about how fast their content changes, so it does not support hand-notes-hold-what-rarely-changes; no idea covers unreviewed instruction-file edits
- 2026-11-17 f-fix-b63: restored and attached to the new idea review-instruction-file-edits as evidence+ (verifier fix-b63, log 10321): a measured finding dropped with a 'no idea covers' store_gap makes the outcome new
