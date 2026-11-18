---
name: Score a trace judge on location, category and rubric agreement
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Score a trace-debugging judge against human labels by span-location accuracy, joint location-and-category accuracy, weighted F1 over categories, and the Pearson correlation of its 0-5 rubric scores with the human ones.

## Sources
- sources/repos/patronus-ai__trail-benchmark.md: TRAIL calculate_scores.py; location and joint accuracy count recall only (unmeasured)

## History
- 2026-11-18 b148: created from the TRAIL repo study
