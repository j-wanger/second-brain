---
name: A code-built failure digest for the retry
kind: technique
attached_to:
  - {to: feedback-names-the-failure, as: technique}
---
Build the retry's failure memory with no model call: status, failing test ids, up to 30 error lines (3,000 characters) and the modified source files.

## Sources
- notes/items/arxiv-org-abs-2610-41433.md: the SIGNAL arm in m1/memory.py

## History
- 2026-11-16 b52: created from the failure-memory study
