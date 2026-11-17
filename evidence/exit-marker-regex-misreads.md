---
name: A grader's exit-marker regex read the wrong line
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
A benchmark builder's judge regex matched the shell trace line of the echo command rather than the echoed exit code, and its three call sites used disagreeing regexes, one reading a single digit.

## Sources
- notes/items/gh-deepsoftwareanalytics-swe-factory.md: SWE-Factory's judge_fail2pass.py, run_evaluation.py and checker.py; observed by code reading, not run

## History
- 2026-11-16 b68: created from SWE-Factory
