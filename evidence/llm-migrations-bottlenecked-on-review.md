---
name: In Google's LLM-assisted code migrations, most landed edits were AI-authored and review speed was the bottleneck
kind: finding
attached_to:
  - {to: review-only-the-anomalies, as: evidence+}
---
In Google's LLM-assisted internal code migrations, 80% of code modifications in landed changes were fully AI-authored and total migration time fell by an estimated 50%; humans usually reverted some model changes, and engineers' review speed was the bottleneck.

## Sources
- sources/web/arxiv-2501-06972.md: ICSE 2025 SEIP experience report, fine-tuned internal Gemini; the time saving is an estimate; simple prompting alone handled only the simplest migrations; long-term quality impact unknown

## History
- 2026-11-24 b185: created from Google's report on LLM-assisted internal code migrations
