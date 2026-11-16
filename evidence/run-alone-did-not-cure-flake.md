---
name: A test put on the run-alone list kept flipping
kind: finding
attached_to:
  - {to: exceptions-retire-by-check, as: evidence+}
---
A flaky test marked to run alone still flipped 4 times on one platform within days; isolation did not cure it, and an in-file timing bound is the inferred cause.

## Sources
- notes/items/github-blog-engineering-engineering-principles-reducing-flaky-builds-by-18x.md: one test on the note author's CI; cause inferred, not tested

## History
- 2026-11-16 b39: created from GitHub's flaky-builds post
