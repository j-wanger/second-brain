---
name: A selected test job ran slower than the sharded full suite
status: dropped
kind: finding
attached_to:
  - {to: judge-part-changes-by-whole-run, as: evidence+}
---
In one small project's CI, a selected Windows test job took 21.0-33.5 minutes as one job, while the full suite in three shards took 8.3-13.7 minutes each; selected macOS suites saved at most about 5 minutes.

## Sources
- notes/items/research-google-pubs-speculative-testing-at-google-with-transition-prediction.md: the note's own CI timing, 3 selected runs and 2 full runs; a small sample

## History
- 2026-11-16 b40: created from Google's speculative testing paper
- 2026-11-16 f-b40: dropped (verifier b40, log 5739): the timings are the note author's measurement of a project's CI, held as an applies line; Google's paper reports nothing of the kind
