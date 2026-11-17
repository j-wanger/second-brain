---
name: Check that derived views build cleanly, not that they match a committed copy
kind: technique
attached_to:
  - {to: note-what-the-record-lacks, as: technique}
---
Rebuild derived views from the hand-written inputs on every run and make the check "the build succeeds": a dangling reference or a cycle fails it. Never compare the output with a committed copy.

## Sources
- notes/items/gh-strictdoc-project-strictdoc.md: core/traceability_index_builder.py and file_traceability_index.py
- notes/items/gh-tach-org-tach.md: tach commits only the declared modules and edges and computes the import graph in the check each run; the graph is printed on demand, never committed
- notes/items/gh-zed-industries-zed-pull-26551.md: Zed regenerates its license artifact in CI from its inputs and never commits it; its trigger path list was narrower than its real inputs

## History
- 2026-11-16 b38: created from StrictDoc
- 2026-11-16 b38: Sources line from tach
- 2026-11-16 b64: Sources line from the Zed CI refactor study
