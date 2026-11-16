---
name: "Report whether a generated patch applied as its own metric"
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
When a harness repairs malformed model diffs before running them, such as by fuzzy matching of context lines, report whether each patch applied as its own metric beside the score.

## Sources
- notes/items/gh-logic-star-ai-swt-bench.md: SWT-Bench extract_patches.py; the note says fuzzy application hides malformed output and is hard to audit

## History
- 2026-11-16 b28: created, from the SWT-Bench repo
