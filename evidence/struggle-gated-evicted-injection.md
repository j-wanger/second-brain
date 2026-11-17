---
name: Inject detailed memory after the first real failure, then evict it
kind: technique
attached_to:
  - {to: memory-timing-schedule, as: technique}
---
Inject the detailed memory record only in the turn after the first real failed validation, ignoring edits to test files, then remove it from context while keeping the agent's reply to it.

## Sources
- notes/items/arxiv-org-abs-2610-27377.md: REM recall and forget paths, Appendix B; record capped at 12,000 characters

## History
- 2026-11-16 b59: created from REM
