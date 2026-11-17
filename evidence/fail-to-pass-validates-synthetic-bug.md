---
name: Keep a synthetic bug only if it flips a passing test
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
Apply each candidate bug, run the suite under a time cap, diff the result against a clean reference run, and keep the bug only if at least one test goes from pass to fail.

## Sources
- notes/items/arxiv-org-abs-2504-21798.md: SWE-smith harness/valid.py, two-minute cap; no equivalent-mutant step beyond discarding bugs that break nothing
- notes/items/gh-swe-bench-swe-smith.md: repo README: one environment per repo, many bugs, keep a bug only if it breaks an existing test
- notes/items/gh-swe-bench-swe-smith.md: repo valid.py and grading.py: four buckets, valid with 1+ FAIL_TO_PASS and 1+ PASS_TO_PASS; timeouts and missing logs own statuses
- sources/repos/SWE-bench__SWE-smith.md: gather.py drops a candidate with a timeout, no pass-to-fail test or no still-passing test

## History
- 2026-11-16 b25: created from SWE-smith
- 2026-11-16 b28: Sources line added, from the SWE-smith repo
- 2026-11-16 b28: Sources line added, second line from the SWE-smith repo (validity buckets)
- 2026-11-17 b104: Sources line from the SWE-smith repo study
