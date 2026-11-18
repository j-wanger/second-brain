---
name: Cross-model review was near chance
kind: finding
attached_to:
  - {to: independent-verifier, as: evidence+}
---
Cross-model code review scored Youden J at most 0.15: lenient reviewers accepted 77-95% of wrong work, and strict ones rejected 41-58% of correct work.

## Sources
- notes/items/arxiv-org-abs-2611-02207.md: BOBA cross-review arm
- sources/repos/amazon-agi__BOBA-bench.md: 21,800 released reviews; reviewers may write and run tests and are right 53% of the time on average

## History
- 2026-11-16 b52: created from BOBA
- 2026-11-17 b113: Sources line from the BOBA-bench repository; 'without tests' dropped from the name, since the repository shows reviewers could write and run tests; statement unchanged
- 2026-11-17 f-b113: detached from run-the-change-to-verify (verifier b113, log 15913): reviewers could write and run tests, so near-chance review does not support 'reading a change cannot show how it behaves'; independent-verifier kept
