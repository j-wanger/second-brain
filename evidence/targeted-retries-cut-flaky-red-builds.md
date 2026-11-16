---
name: Targeted retries cut flaky red builds from 9% to under 0.5%
kind: finding
attached_to:
  - {to: retry-only-on-the-cause, as: evidence+}
  - {to: fix-the-flaky-head, as: evidence+}
---
In one monolith, red builds caused by flaky tests fell from 1 in 11 commits (about 9%) to under 0.5% (1 in 200) within about six weeks, after cause-targeted retries and impact-ranked fixes.

## Sources
- notes/items/github-blog-engineering-engineering-principles-reducing-flaky-builds-by-18x.md: GitHub 2020 post; one monolith, no code or data released

## History
- 2026-11-16 b39: created from GitHub's flaky-builds post
