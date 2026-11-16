---
name: Grep beat language-server references on renames
kind: finding
attached_to:
  - {to: hybrid-retrieval, as: evidence+}
---
On multi-file renames, grep scored 1.00 pass@1 against 0.67 for location-only and 0.83 for inline-text language-server arms; both server arms missed a comment, which semantic references exclude.

## Sources
- notes/items/arxiv-org-abs-2608-13568.md: renames verified by execution in verify_rename.py; small N

## History
- 2026-11-16 b30: created from the LSP-versus-grep study
