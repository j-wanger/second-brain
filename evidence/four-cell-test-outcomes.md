---
name: Sort each generated test by its result on buggy and reference code
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Run each generated test on the buggy original and on a reference: fails buggy and passes reference finds the bug; both fail is a bad test; both pass is shared behaviour; passes buggy and fails reference validates the bug.

## Sources
- notes/items/arxiv-org-abs-2412-14137.md: the paper's oracle design; the last cell is hidden by a pure kill count
- notes/items/arxiv-org-abs-2603-23448.md: c-CRAB sends a missed comment-to-test back with its cell named (passes both, inverted, fails both, crashes instead of asserting), up to three tries
- notes/items/arxiv-org-abs-2607-28871.md: replays each agent validation event in fresh containers on buggy code plus test patch, the candidate, and gold fix plus test patch; fail-on-bug and pass-on-gold is bug-discriminating
- notes/items/gh-deepsoftwareanalytics-swe-factory.md: SWE-Factory runs the eval script before and after the gold patch; nonzero then zero is fail2pass, the other three pairs and a missing exit marker are separate classes
- sources/repos/DeepSoftwareAnalytics__swe-factory.md: judge_fail2pass.py, exit codes before and after gold

## History
- 2026-11-16 b10: created from the test-generator design-choices preprint
- 2026-11-16 b17: Sources line from c-CRAB; statement unchanged
- 2026-11-16 b68: Sources line from SWE-Factory
- 2026-11-17 b91: Sources line added, from the SWE-Factory repository
