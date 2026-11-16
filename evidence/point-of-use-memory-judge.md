---
name: Judge each delivered memory entry against context without it
kind: technique
attached_to:
  - {to: quote-bound-judgment, as: technique}
---
Judge each delivered memory entry against its prior context with that delivery removed, merging identical repeats still visible into one span; code checks the judge fully read every cited step, and incomplete evidence stays undetermined.

## Sources
- notes/items/arxiv-org-abs-2611-01718.md: Sec 3.1-3.5; the judge cost 77,329 calls, about 5 per span, 31.5 hours for 15,271 judged spans

## History
- 2026-11-16 b30: created from MemUse
