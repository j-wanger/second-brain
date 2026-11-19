---
name: Structured selection beat truncation at a tight compaction budget but lost when more fit
kind: finding
attached_to:
  - {to: learn-the-context-policy, as: evidence+}
---
On 300 synthetic sessions of about 7 KB, a 1200-byte graph selection kept 83.4% of must-remember details against 25.5% for window truncation and 43.2% for uniform sampling; at 2400 bytes uniform sampling won, 86.8% to 84.1%.

## Sources
- sources/repos/icyaaaww__dsh-soul.md: docs/SKELETON-BENCH.md; synthetic, deterministic scenarios; the summary stand-in is uniform sampling, not a model; most memory items extractable by design; environment facts scored 17.7% and 0%

## History
- 2026-11-17 b132: created from the dsh-soul repository
- 2026-11-19 b169: moved from keep-loaded-context-small to learn-the-context-policy (consolidation): the best fixed selection policy flipped with the budget, so no fixed policy won everywhere
