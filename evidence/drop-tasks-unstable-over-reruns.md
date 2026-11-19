---
name: Drop any task whose validation outcome changes on rerun
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Run each task's suite with the test patch alone, then with the fix, and require a fail-to-pass test. Repeat each run three times and drop any task whose outcome changes.

## Sources
- notes/items/arxiv-org-abs-2602-23866.md: SWE-rebench V2 validation, sec 3.3; this removed 970 tasks
- sources/repos/logic-star-ai__swt-bench.md: determine_filter.py keeps only instances the gold patch resolves without error in all 5 validation runs

## History
- 2026-11-16 b17: created from SWE-rebench V2
- 2026-11-16 b21: Sources line from SWE-sweep; statement unchanged
- 2026-11-16 f-b21: SWE-sweep Sources line removed (verifier b21: it filters tests from recorded runs and a reviewed list with one run per check, not three repeats or a fail-to-pass check); moved to check-the-scoring-instrument
- 2026-11-18 b139: Sources line from the SWT-Bench repo study; statement unchanged
- 2026-11-19 b169: moved from check-the-scoring-instrument to measure-checker-on-a-panel (consolidation): drops tasks whose checker outcome flips over reruns on the same patch, so a checker that rejects valid work at random is removed
- 2026-11-19 f-b169: verifier b169 (log 22710): restored to check-the-scoring-instrument (technique): rerunning to confirm outcomes reproduce is the replay invariant that idea names; detached from measure-checker-on-a-panel, since fail-to-pass plus one gold pass is the one-reference check that idea says overrates a checker
