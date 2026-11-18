---
name: Detect test-double commits from identifiers added and not deleted
kind: technique
attached_to:
  - {to: agents-add-more-test-doubles, as: technique}
---
Count a test commit as adding a double when its added lines carry an identifier containing dummy, stub, spy, mock, fake or monkeypatch that is absent from its deleted lines; 94% precision on 100 hand checks.

## Sources
- notes/items/arxiv-org-abs-2602-00409.md: find_new_mock_identifiers in src/process_repos.py; Python patch counts only as a decorator or with target
- sources/repos/andrehora__agent-mock-detection.md: process_repos.py, TEST_DOUBLE_TYPES list; identifiers also found in deleted lines are excluded

## History
- 2026-11-17 b79: created from the over-mocking study
- 2026-11-17 b113: Sources line from the agent-mock-detection repository; statement unchanged
