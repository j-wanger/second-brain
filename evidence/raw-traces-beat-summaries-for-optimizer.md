---
name: A harness optimizer did better reading raw traces than summaries
aliases: [full history to the proposer]
kind: finding
attached_to:
  - {to: derive-from-raw-not-prior-summaries, as: evidence+}
---
A coding agent proposing harness changes reached median 50.0 (best 56.7) with full prior code and traces, against 34.6 (41.3) with scores only and 34.9 (38.7) with scores plus model summaries. Summaries did not recover the signal.

## Sources
- notes/items/arxiv-org-abs-2603-28052.md: Meta-Harness Table 3, text classification; one proposer model only
- notes/items/gh-stanford-iris-lab-meta-harness.md: the repo's note restates Table 3 medians; measured on text classification only, transfer to coding inferred
- notes/items/gh-stanford-iris-lab-meta-harness-tbench2-artifact.md: the artifact study restates the paper's claim that the proposer did better with raw traces and code than with summaries; read from the abstract

## History
- 2026-11-16 b6: created from Meta-Harness
- 2026-11-16 b32: Sources line added, from the Meta-Harness repo
- 2026-11-16 b60: Sources line from the Terminal-Bench 2 artifact study; statement unchanged
