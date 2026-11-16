---
name: Test that deleted lines stay gone by reading the source as text
kind: technique
attached_to:
  - {to: passing-code-still-erodes, as: technique}
---
Read the source as text and assert the normalized deleted lines are absent, file-wide or in a stable enclosing scope, never importing project code; keep a test only if it fails on base and passes on the reference fix.

## Sources
- notes/items/arxiv-org-abs-2607-28887.md: section 3 and Appendix C; 34 of 39 retrofitted tests kept; renaming defeats a text-absence check

## History
- 2026-11-16 b33: created from To Add Is Machine, To Delete Is Human
