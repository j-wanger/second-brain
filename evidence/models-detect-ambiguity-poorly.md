---
name: Models asked to spot ambiguity flagged clear text too
kind: finding
attached_to:
  - {to: find-ambiguity-by-divergent-readings, as: evidence+}
---
Asked whether a requirement is ambiguous, models reached about 50% precision; Claude-3.5's recall exceeded 96% but it also flagged clear requirements, and localization of the ambiguous part rarely exceeded 23%.

## Sources
- notes/items/arxiv-org-abs-2604-21505.md: Orchid RQ3, graded by a GPT-4 judge with 96% agreement with humans on 50 samples

## History
- 2026-11-16 b26: created from Orchid
