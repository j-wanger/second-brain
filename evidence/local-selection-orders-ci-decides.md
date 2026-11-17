---
name: Local test selection orders tests; CI's full suite decides
kind: technique
attached_to:
  - {to: cost-beside-accuracy, as: technique}
---
Since a text scan cannot find every way a test reaches a module, local test selection only decides what runs first; CI runs the full suite of the touched surface, and a miss costs one CI round trip.

## Sources
- notes/items/kiro-dev-blog-software-factory-1000-prs.md: scripts/local-gate.py and run_scoped_tests.py docstring

## History
- 2026-11-16 b39: created from the KiroCrew post
- 2026-11-16 b39: Sources line added from the second Linear note
- 2026-11-16 f-b39: attachment moved from measure-checker-on-a-panel to cost-beside-accuracy (verifier b39, log 5458): keeping selection advisory scores nothing; Linear Sources line removed (log 5492): Linear has no local selection that only orders tests
