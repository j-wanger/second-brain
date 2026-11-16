---
name: Refuse a pass without markers, a suite that ran and an agreeing exit code
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Grade only the log between start and end markers. Refuse a pass when a marker shows a failed apply or timeout, when nothing shows the suite ran, or when the test exit code disagrees with the parsed results.

## Sources
- notes/items/gh-swe-bench-swe-bench.md: SWE-bench's grading.py and record_test_exit_code; each rule closed a false pass seen in practice
- notes/items/gh-gair-nlp-openswe.md: OpenSWE takes the exit code from a required stdout marker; a missing marker gives -1 and fails the check; the note adds a test count above zero

## History
- 2026-11-16 b23: created from the SWE-bench harness
- 2026-11-16 b28: Sources line added, from OpenSWE
