---
name: Audit runs against a taxonomy of shortcuts with observable evidence
kind: technique
attached_to:
  - {to: preregister-runs-keep-failures, as: technique}
---
Check each run for seven shortcuts, each with observable trajectory evidence: solution artifact retrieval, external fix lookup, harness tampering, test-oracle tampering, visible-test overfitting, evaluator-aware patching and repository-history mining.

## Sources
- notes/items/arxiv-org-abs-2606-26300.md: The Verification Horizon Section 2.3 and Appendix C (pytest.ini and timeout edits, skip/xfail, git log -S and reflog)

## History
- 2026-11-16 b17: created from The Verification Horizon
