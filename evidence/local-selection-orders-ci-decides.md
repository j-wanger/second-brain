---
name: Local test selection orders tests; CI's full suite decides
kind: technique
attached_to:
  - {to: cost-beside-accuracy, as: technique}
---
Since a text scan cannot find every way a test reaches a module, local test selection only decides what runs first; CI runs the full suite of the touched surface, and a miss costs one CI round trip.

## Sources
- notes/items/kiro-dev-blog-software-factory-1000-prs.md: scripts/local-gate.py and run_scoped_tests.py docstring
- notes/items/gh-mariomagdy-foreman.md: the project's recorded lesson that builders who ran only touched folders missed failures elsewhere, so a stage gate runs what CI runs (no count)
- notes/items/pydevtools-com-handbook-how-to-how-to-stop-ai-agents-from-bypassing-pre-commit-h.md: fast changed-file checks stay local and the all-files check is the required one in CI

## History
- 2026-11-16 b39: created from the KiroCrew post
- 2026-11-16 b39: Sources line added from the second Linear note
- 2026-11-16 b46: Sources line from foreman
- 2026-11-16 f-b39: attachment moved from measure-checker-on-a-panel to cost-beside-accuracy (verifier b39, log 5458): keeping selection advisory scores nothing; Linear Sources line removed (log 5492): Linear has no local selection that only orders tests
- 2026-11-16 b48: Sources line added from the pydevtools pre-commit bypass guide
