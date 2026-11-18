---
type: run
id: check-repo-double-ingest
preregistered: true
tests: [dedupe-memory-at-write, memory-index-retrieve-read, derive-from-raw-not-prior-summaries]
feature: repo-study
artifacts: [scripts/check_double_ingest.py, review/runs/double-ingest/]
status: done
---
## Question
The 730 repo study notes (b86 to b165) re-read repositories that older research notes had already covered. How often did the store end up with the same repository's same mechanism twice: one item citing both notes, or two items, one from each note, attached to the same idea?

## Design
Code only (scripts/check_double_ingest.py). A study note `sources/repos/<owner>__<repo>.md` and an older note `notes/items/gh-<owner>-<repo>.md` cover the same repository. For each such pair, count: (a) items citing both notes; (b) rival pairs: an evidence item citing only the study note and one citing only the older note, attached to the same idea, whose statements share at least 0.35 word overlap (Jaccard over words of 4+ letters). A sample of 20 rival pairs is then read by hand to estimate how many are true duplicates.

## Prediction
At least half of the studied repositories have an older note. Rival pairs are at least 5% of the evidence items created from study notes, and at least half of the sampled rival pairs are true duplicates. Wrong if any of the three falls short.

## Results
Scored by scripts/check_double_ingest.py (review/runs/double-ingest/).
- Studied repositories with an older note on the same repository: 381 of 730 (0.522).
- Items citing both the older note and the study note of one repository: 473.
- Rival pairs at the preregistered 0.35 threshold: 1, out of 3789 evidence items created from study notes (share 0.0003). On reading, that pair is not a duplicate: a finding (a one-mistake solution failing its tasks) and the technique it measured (write one-mistake wrong solutions).
- Exploratory, not preregistered: at 0.2, 21 rival pairs (review/runs/double-ingest/rivals-0.2.txt). Read by hand, none is a true duplicate: they are findings beside the technique they measure, or different measurements of one system or benchmark.
- Effect on the admission test: of 246 ideas citing two or more source paths, 0 fall below two independent sources once an older note and a study note of one repository count as one.

The prediction was wrong. Re-reading a repository produced double citations on the same item, not rival items.

## Limits
The pairing uses file names (owner and repository), so an older note filed under another name is missed. Word overlap finds rival items only when their statements share wording. Hand reading by one reader (Claude), not blind to the hypothesis.

## For each idea
- dedupe-memory-at-write: limits: the store's write path mostly deduplicated by attaching the second note to the existing item. The residual cost is double counting of one repository as two sources (473 items), not rival items.
- memory-index-retrieve-read: supports: resolvers that looked up existing items before writing found the existing item in nearly every case (1 rival pair at 0.35 out of 3789).
- derive-from-raw-not-prior-summaries: no decision: the check does not show whether study notes, read from the code, corrected anything the older notes had said.
