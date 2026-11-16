---
name: Drop a generated test that flips on a correct implementation
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
When grading tests against correct implementations, drop a test that fails then passes on the same correct implementation as flaky; count it as neither a false failure nor a mutant kill.

## Sources
- notes/items/github-blog-engineering-engineering-principles-reducing-flaky-builds-by-18x.md: proposed by the note for a test-designer grader; not built

## History
- 2026-11-16 b39: created from GitHub's flaky-builds post
