---
name: A 40x token gap came from mixing per-request and cumulative counts
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
Assuming the run used the harness version read, a paper's 40x token gap compared one harness's latest-request usage with others' cumulative sums: its median per-trial total, 13.7K and 16.3K over 16-22 turns, was about one first-turn input (about 15K).

## Sources
- notes/items/arxiv-org-abs-2607-22585.md: the note's own check of Goose's source at the last commit before the runs, assuming the harness ran that version; the paper recorded tokens_source but never checked it; true gap inferred a few times

## History
- 2026-11-17 b71: created from the scaffold-effect paper
- 2026-11-17 f-b71: verifier b71 (log 11051): statement and Sources line carry the note's hedge that the run used the Goose version read
