---
name: Score a trace judge on location, category and rubric agreement
status: dropped
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Score a trace-debugging judge against human labels by span-location accuracy, joint location-and-category accuracy, weighted F1 over categories, and the Pearson correlation of its 0-5 rubric scores with the human ones.

## Sources
- sources/repos/patronus-ai__trail-benchmark.md: TRAIL calculate_scores.py; location and joint accuracy count recall only (unmeasured)

## History
- 2026-11-18 b148: created from the TRAIL repo study
- 2026-11-18 f-b148: dropped (verifier b148, log 19851): measure-checker-on-a-panel already holds TRAIL's scoring code from the paper note as recall-only, the flaw to avoid (a judge spraying spans scores higher), so filing the same scoring as a technique to follow contradicted it
