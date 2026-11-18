---
name: Refuse a pass without markers, a suite that ran and an agreeing exit code
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Grade only the log between start and end markers. Refuse a pass when a marker shows a failed apply or timeout, when nothing shows the suite ran, or when the test exit code disagrees with the parsed results.

## Sources
- notes/items/gh-swe-bench-swe-bench.md: SWE-bench's grading.py and record_test_exit_code; each rule closed a false pass seen in practice
- notes/items/gh-cooperbench-cooperbench.md: CooperBench eval/sandbox.py: a pass needs exit code 0 and at least one parsed passing test; test files are stripped from the agent patch first
- notes/items/gh-gair-nlp-openswe.md: OpenSWE takes the exit code from a required stdout marker; a missing marker gives -1 and fails the check; the note adds a test count above zero
- notes/items/arxiv-org-abs-2611-09802.md: a verify step counts only with "N passed" and no "no tests ran"; the stop check should judge its own exit code and count
- notes/items/arxiv-org-abs-2609-04167.md: apply failures exit 90/91
- notes/items/gh-godagoo-slopcheck-deslop.md: unrun suite is -1, not zero
- sources/repos/SKYLENAGE-AI__SWE-CI.md: run.py keeps an epoch only when pytest returns 0 or 1 and wrote a report; agents are told not to run tests themselves
- sources/repos/SWE-bench__SWE-bench.md: grading.py voids a non-zero test exit with no failure in the log, and calls a run with no parsed results and no sign the suite ran invalid
- sources/repos/facebookresearch__swe-sweep.md: cargo_snapshot.py marks an error when a non-zero exit reports no case, or a filter matches nothing

## History
- 2026-11-16 b23: created from the SWE-bench harness
- 2026-11-16 b28: Sources line added, from OpenSWE
- 2026-11-16 b27: Sources line from the CooperBench repo
- 2026-11-16 m-b27: repaired merge damage from parallel lanes; duplicated Sources and History blocks joined into one item, every lane's lines kept; statement unchanged
- 2026-11-16 b34: Sources line from the stale instruction files study
- 2026-11-16 b42: source added from the review-constraint test paper
- 2026-11-16 b60: Sources line from slopcheck-deslop; statement unchanged
- 2026-11-17 b104: Sources line from the SWE-CI repo study
- 2026-11-17 b104: Sources line from the SWE-bench repo study
- 2026-11-17 b125: Sources line added from the SWE-sweep repo study
