---
name: Every listed test must fail when the target is stubbed out
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Run the writer's tests on the base code, replace the function under test with a stub (raise, pass, no-op return), and rerun. Pass only if every listed test that passed on baseline now fails.

## Sources
- notes/items/arxiv-org-abs-2605-08366.md: SWE Atlas mutation check (all_pass_to_fail); one mutant per task, so a test aimed at a different helper fails the whole task
- sources/repos/scaleapi__SWE-Atlas.md: repo study, tw evaluate_tests.py: relevant tests must pass on real code, then all fail after a skeleton swap; reward ANDs rubrics, manifest and mutation

## History
- 2026-11-16 b56: created from SWE Atlas; the Sources cap on find-pseudo-tested-methods was already exceeded, and this one grades each listed test rather than each method
- 2026-11-18 b154: Sources line from the SWE Atlas repo study; statement unchanged
