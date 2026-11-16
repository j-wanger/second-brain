---
name: Grader log parsers hid as many wrong patches as weak tests did
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
A benchmark's log parsers misread about 54% of annotated instances, hiding 64 more wrong patches in Lite and 79 in Verified. With weak tests, correcting all wrong passes changed ranks for 40.9% and 24.4% of leaderboard entries.

## Sources
- notes/items/arxiv-org-abs-2506-09289.md: UTBoost; per-repo regex parsers; the fix keeps a queue of recent log lines and searches backward for the real test name when a match is not one

## History
- 2026-11-16 b16: created from UTBoost
