---
name: Keep flake evidence streams apart and tagged by source
kind: technique
attached_to:
  - {to: fix-the-flaky-head, as: technique}
---
Collect flake evidence from separate, tagged streams: a periodic main-branch run on deliberately constrained machines, and landing-CI results as a second stream.

## Sources
- notes/items/uber-com-blog-flaky-tests-overhaul.md: Uber's Testopedia; unmeasured

## History
- 2026-11-16 b48: created from Uber's flaky-tests overhaul post
