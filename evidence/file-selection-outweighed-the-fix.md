---
name: Finding the right test file mattered more than knowing the fix
kind: finding
attached_to:
  - {to: separate-retrieval-from-use, as: evidence+}
---
Model test-file selection was 56-62% accurate against 15.4% for BM25; removing it cost about 8.5-9 points, while giving the golden fix in the prompt added only 1 point.

## Sources
- notes/items/arxiv-org-abs-2412-02883.md: TDD-Bench Verified ablations of Auto-TDD

## History
- 2026-11-16 b25: created from TDD-Bench Verified
