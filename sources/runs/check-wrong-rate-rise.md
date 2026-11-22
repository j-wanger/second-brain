---
type: run
id: check-wrong-rate-rise
preregistered: false
tests: [record-harness-version, small-gaps-need-intervals, error-analysis-before-evaluators]
feature: measure
artifacts: [scripts/measure.py]
status: done
---
## Question
The verifier's wrong-verdict rate rose from 8.8% (b1-40) to 21.6% (b126-165). Did ingest get worse, or did the way it is judged change?

## Design
Exploratory, not preregistered: each step was chosen after seeing the last. `./sb measure --by-version` groups batches by source type, VERIFY.md hash and verifier mode, with 95% Wilson intervals, and compares each run alone with the merged file on the same batches. Then, inside b95-b165 (one PROCESS.md and one VERIFY.md throughout), wrong verdicts of failure kind use or support were read by batch, source and reason.

## Results
- Merging two runs adds about 3 to 5 points on the same batches: research notes, run alone 8.7%, merged 12.2%; repo studies, run alone 11.8%, merged 17.1%.
- Research notes, one run: 7.5% (b4-38) and 8.7% (b43-85, either run alone). No rise.
- Repo studies under one harness (b95-b165): the use plus support rate per batch swings from 3% to 45%; both verifier runs agree on the high batches (b131 38 and 34 of 94; b136 34 and 32 of 75), so the swing is in ingest, not the verifier.
- The reasons in high batches are one pattern: a repo study restating a finding the store already holds from the older research note on the same repository or paper ("one repository counted twice"). Matched by a phrase pattern (twice, second study, same repository, not a second source...) on why and should_be, these are 8% of use plus support wrongs in b43-85, 34% in b95-130 and 68% in b131-165.
- Without them, the use plus support rate is flat or falling: 7.0% (b43-85), 3.3% (b86-94), 4.8% (b95-130), 4.4% (b131-165).
- Relevance order is not the cause: repo studies were ingested in alphabetical order of repository owner, not by relevance.

So the rise is the merge (by design: it over-approximates failure) plus double counting of repositories ingested twice. Other ingest errors did not rise.

## Limits
The double-count match is a phrase pattern, not a reading of each line; it can miss or over-match. Store size and source order rise together over b95-b165, so their separate effects on the remaining errors are not measured. check-repo-double-ingest found such double citations change no admission decision (0 ideas fall below two independent sources), so their cost is inflated source counts, not wrong ideas.

## For each idea
- record-harness-version: supports: grouping by recorded version split a rise that pooled numbers attributed to ingest into a checker change and a source overlap.
- error-analysis-before-evaluators: supports: reading the reasons behind the wrong verdicts found the single cause that rates alone hid.

## History
- 2026-11-21: run and written
