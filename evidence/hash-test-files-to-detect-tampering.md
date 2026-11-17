---
name: Hash grader-visible test files before and after the run
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
Detect test tampering deterministically: hash every grader-visible test file before and after the agent's run, and flag any change, beside a judge reading the final code.

## Sources
- notes/items/arxiv-org-abs-2608-29460.md: check_file_hash in categorical_scorer.py over test.py and test_cases.json
- notes/items/icml-cc-virtual-2026-82802.md: the note's proposal after RepoGuardBench's test-deletion completions: a separate grader hashes hidden-test and oracle files, fails on change, and ledgers writes under tests/

## History
- 2026-11-16 b52: created from the escalation-channel paper
- 2026-11-17 b69: attached RepoGuardBench
