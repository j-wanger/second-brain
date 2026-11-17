---
name: Unpaginated fetches silently cut a dataset's PR threads at 30 items
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
Two releases of a mined agent pull-request dataset cut per-PR comments, reviews, commits and timelines at 30 items because the fetches were unpaginated; every study built on those thread tables inherits the truncation.

## Sources
- notes/items/arxiv-org-abs-2602-09185.md: AIDev dataset card, v3 and v4, fixed in October 2026

## History
- 2026-11-17 b79: created from the AIDev dataset paper
