---
name: Regex extraction kept recurring details that model summaries dropped
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
Model-written compaction summaries kept at most 16% of recurring details (paths, SHAs, IDs); a regex extractor kept 79.1%.

## Sources
- notes/items/arxiv-org-abs-2610-31710.md: Compact-Bench Recurring-Detail Retention, 146 sessions; case-sensitive substring recall, not tied to task completion

## History
- 2026-11-16 b59: created from Compact-Bench
