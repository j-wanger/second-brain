---
name: Many tests flake sometimes, very few flake a lot
kind: finding
attached_to:
  - {to: fix-the-flaky-head, as: evidence+}
---
In one monolith, about a quarter of tests had flaked on three or more branches in two years, but only 0.4% had failed 100 times or more.

## Sources
- notes/items/github-blog-engineering-engineering-principles-reducing-flaky-builds-by-18x.md: GitHub's numbers from the post

## History
- 2026-11-16 b39: created from GitHub's flaky-builds post
