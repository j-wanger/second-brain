---
name: Local test selection orders tests; CI's full suite decides
kind: technique
attached_to:
  - {to: validate-test-selection-against-full-suite, as: technique}
---
Since a text scan cannot find every way a test reaches a module, local test selection only decides what runs first; CI runs the full suite of the touched surface, and a miss costs one CI round trip.

## Sources
- notes/items/kiro-dev-blog-software-factory-1000-prs.md: scripts/local-gate.py and run_scoped_tests.py docstring
- notes/items/gh-mariomagdy-foreman.md: the project's recorded lesson that builders who ran only touched folders missed failures elsewhere, so a stage gate runs what CI runs (no count)

## History
- 2026-11-16 b39: created from the KiroCrew post
- 2026-11-16 b39: Sources line added from the second Linear note
- 2026-11-16 b46: Sources line from foreman
- 2026-11-16 f-b39: attachment moved from measure-checker-on-a-panel to cost-beside-accuracy (verifier b39, log 5458): keeping selection advisory scores nothing; Linear Sources line removed (log 5492): Linear has no local selection that only orders tests
- 2026-11-16 b48: Sources line added from the pydevtools pre-commit bypass guide
- 2026-11-16 f-b48: Sources line from pydevtools-com-handbook removed (verifier b48, log 7163): the post gives no local test selection or its rationale; same topic only
- 2026-11-19 b170: moved from cost-beside-accuracy to validate-test-selection-against-full-suite (consolidation): member of the new idea validate-test-selection-against-full-suite: local selection only orders; the full suite in CI decides (f-b39, log 5458, filed it on cost-beside-accuracy only for want of a selection idea, f-b32 log 4258)
