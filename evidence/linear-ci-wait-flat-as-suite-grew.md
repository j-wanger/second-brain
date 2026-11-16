---
name: Cutting per-job fixed cost kept PR wait flat as agents grew the suite
kind: finding
attached_to:
  - {to: judge-part-changes-by-whole-run, as: evidence+}
---
With agents adding about 2,000 tests a week, one company kept every test and cut each job's fixed cost instead: PR wait fell from over 6 minutes to just over 5, and runner time per test roughly halved.

## Sources
- notes/items/linear-app-blog-ci-bottleneck-reworked.md: Linear 2026 post, read through a summarizing fetch tool; one company, no public code
- notes/items/linear-app-now-ci-bottleneck-reworked.md: the same post read directly; the two tracked measures were PR wait and runner time per test

## History
- 2026-11-16 b39: created from Linear's CI post
- 2026-11-16 b39: Sources line added from the second Linear note
