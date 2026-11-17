---
name: A small CI's flaky failures had the same long tail
kind: finding
attached_to:
  - {to: fix-the-flaky-head, as: evidence+}
---
On a small repository's CI, 58 first-attempt file failures all passed on the same leg in the final attempt; 26 files flipped, and the top 7 held 32 of the 58 (55%).

## Sources
- notes/items/github-blog-engineering-engineering-principles-reducing-flaky-builds-by-18x.md: the note author's count from one month of CI suite records; undercounts, since runs superseded by a new push are missing

## History
- 2026-11-16 b39: created from GitHub's flaky-builds post
- 2026-11-16 b45: Sources line from the gotestsum study
- 2026-11-16 f-b45: gotestsum Sources line removed (verifier b45, log 6614): it repeats the same count from the same records and does not support the long-tail split
