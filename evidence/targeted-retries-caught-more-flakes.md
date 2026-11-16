---
name: Cause-targeted retries caught far more flakes than same-build reruns
kind: finding
attached_to:
  - {to: retry-only-on-the-cause, as: evidence+}
---
Comparing builds of the same tree hash plus one same-build rerun caught 25% of flaky failures; three retries each aimed at a cause (same process, shifted time, fresh host) caught 90%.

## Sources
- notes/items/github-blog-engineering-engineering-principles-reducing-flaky-builds-by-18x.md: GitHub's numbers from the post; no data released

## History
- 2026-11-16 b39: created from GitHub's flaky-builds post
