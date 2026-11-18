# Own-run records (v1, 2026-11-18)

second-brain produces evidence about its own ideas by running controlled checks on itself. Each run is one record in `sources/runs/<id>.md`, ingested like any source: its findings become evidence+ or evidence- on the ideas it tests, with every number checked against the record. All own runs together count as **one** independent source for the admission test (they are studies of one system).

A record is written in two steps, both committed:
1. **Before the run**: question, ideas tested (slugs), design (arms, sample, measure, what counts as a hit), and a prediction with the threshold that would make it wrong. Commit it before any result exists.
2. **After the run**: results with numbers, computed by a committed script; limits; what it means for each idea (supports, limits, or no decision). Never edit the preregistered part; add below it.

Records for runs done before this format existed are marked `preregistered: false`.

```
---
type: run
id: <id>
preregistered: true|false
tests: [<idea slug>, ...]
feature: <second-brain feature slug>
artifacts: [<repo paths of raw outputs, scripts, commits>]
status: planned|done
---
## Question
## Design
## Prediction
## Results
## Limits
## For each idea
- <slug>: supports|limits|no decision: <one sentence>
```
