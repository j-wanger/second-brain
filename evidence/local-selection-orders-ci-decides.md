---
name: Local test selection orders tests; CI's full suite decides
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Since a text scan cannot find every way a test reaches a module, local test selection only decides what runs first; CI runs the full suite of the touched surface, and a miss costs one CI round trip.

## Sources
- notes/items/kiro-dev-blog-software-factory-1000-prs.md: scripts/local-gate.py and run_scoped_tests.py docstring
- notes/items/linear-app-now-ci-bottleneck-reworked.md: Linear gates whole jobs by touched paths, then runs the whole suite, which cannot miss a test outside the change (inferred from the post)

## History
- 2026-11-16 b39: created from the KiroCrew post
- 2026-11-16 b39: Sources line added from the second Linear note
