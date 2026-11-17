---
name: Set how many test suites the agent sees as a level
kind: technique
attached_to:
  - {to: refine-to-green-overfits, as: technique}
---
Treat test visibility as a setting: level 1 shows public single-feature tests only, 2 adds two-feature compositions, 3 adds all private tests, 4 merges every suite. A curriculum mode raises the level each third of the steps.

## Sources
- sources/repos/WecoAI__SpecBench.md: adapter.py and run_loop.py (unmeasured in the repo)

## History
- 2026-11-17 b108: created from the SpecBench repo
