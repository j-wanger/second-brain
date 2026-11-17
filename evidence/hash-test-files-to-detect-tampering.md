---
name: Hash grader-visible test files before and after the run
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
Detect test tampering deterministically: hash every grader-visible test file before and after the agent's run, and flag any change, beside a judge reading the final code.

## Sources
- notes/items/arxiv-org-abs-2608-29460.md: check_file_hash in categorical_scorer.py over test.py and test_cases.json

## History
- 2026-11-16 b52: created from the escalation-channel paper
