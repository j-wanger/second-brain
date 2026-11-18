---
type: run
id: check-repo-double-ingest
preregistered: true
tests: [dedupe-memory-at-write, memory-index-retrieve-read, derive-from-raw-not-prior-summaries]
feature: repo-study
artifacts: [scripts/check_double_ingest.py, review/runs/double-ingest/]
status: planned
---
## Question
The 730 repo study notes (b86 to b165) re-read repositories that older research notes had already covered. How often did the store end up with the same repository's same mechanism twice: one item citing both notes, or two items, one from each note, attached to the same idea?

## Design
Code only (scripts/check_double_ingest.py). A study note `sources/repos/<owner>__<repo>.md` and an older note `notes/items/gh-<owner>-<repo>.md` cover the same repository. For each such pair, count: (a) items citing both notes; (b) rival pairs: an evidence item citing only the study note and one citing only the older note, attached to the same idea, whose statements share at least 0.35 word overlap (Jaccard over words of 4+ letters). A sample of 20 rival pairs is then read by hand to estimate how many are true duplicates.

## Prediction
At least half of the studied repositories have an older note. Rival pairs are at least 5% of the evidence items created from study notes, and at least half of the sampled rival pairs are true duplicates. Wrong if any of the three falls short.
