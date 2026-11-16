---
name: Scan for orphaned support code before removing tests
aliases: [deadcode scan before removal]
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
Removed tests orphan support files and exports that ordinary CI misses, so after this was observed, dead-code scans were made to run before every removal batch.

## Sources
- notes/items/gh-openclaw-openclaw-tree-main-agents-skills-test-audit.md: added to the test-audit skill on 2026-10-19
- notes/items/gh-openclaw-openclaw-blob-main-test-test-audit-ledger-md.md: the audit reference says to run all dead-code scans after removal

## History
- 2026-11-16 b8: created from the test-audit skill
- 2026-11-16 b38: Sources line from the test-audit ledger
