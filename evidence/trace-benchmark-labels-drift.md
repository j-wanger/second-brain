---
name: A trace benchmark's ground truth had drifting labels and a skipped file
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
Parsed locally, a trace-error benchmark's ground truth held about 15 label spelling variants that the scorer papered over with substring matching, and one invalid JSON file was skipped silently, so headline numbers rest on 147 of 148 traces.

## Sources
- notes/items/arxiv-org-abs-2505-08638.md: TRAIL ground-truth files and calculate_scores.py, verified by parsing

## History
- 2026-11-17 b76: created from TRAIL
