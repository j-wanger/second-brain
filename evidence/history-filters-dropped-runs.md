---
name: A test history silently lost runs to its own keys and filters
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
In a CI flaky-rate reporter, keying history by a test name rewritten between store and compare broke the rate reports (issue #152), and filtering runs by branch name alone dropped merge-queue runs from history (issue #255).

## Sources
- notes/items/gh-ctrf-io-github-test-reporter.md: closed issues; the note's fix is to key by a repo-relative path

## History
- 2026-11-16 b21: created from ctrf github-test-reporter
