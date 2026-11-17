---
name: Label a test red twice at one commit as a probable real failure
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Record a test that fails twice in a row at the same commit under its own label and treat it as a probable real failure, not a flake, since most flaky tests never fail twice running.

## Sources
- notes/items/cs-gmu-edu-winglam-publications-2020-lametal20issre-pdf.md: the note's inference from the streak data; store-only-proven-flaky-symptoms instead records a repeat failure as failed again, not as real
- notes/items/uber-com-blog-flaky-tests-overhaul.md: a test that fails once and passes an identical retry is flaky; a consistently failing test is marked separately as a real break

## History
- 2026-11-16 b43: created from Lam et al., flaky-test reruns (ISSRE 2020)
- 2026-11-16 b48: Sources line added from Uber's flaky-tests overhaul post
