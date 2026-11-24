---
name: "Token counts and dollar cost ranked memory systems differently"
kind: finding
attached_to:
  - {to: state-the-score-definition, as: evidence+}
---
On one memory benchmark fold, a hybrid memory's estimated cost per successful task was $0.038322177 against $0.039526003 for verbatim memory (ratio 0.970), although it processed 261607956 tokens against 5430642.

## Sources
- sources/repos/iroiro147__dreambench-swe.md: estimated dollars from a cost-frontier script whose pass rates differ from the main ones; the doc does not explain why the extra tokens cost so little

## History
- 2026-11-23 b177: created from DreamBench-SWE note item 12 (measurement lens)
