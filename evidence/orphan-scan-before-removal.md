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
- notes/items/testing-googleblog-com-2023-04-sensenmann-code-deletion-at-scale-html.md: a probe found two modules stranded when a commit deleted their only consumer and its test; check after each cut for modules that lost their last consumer
- notes/items/yunjeongiya-github-io-posts-035-en.md: history showed two cuts that removed the last production callers of helpers and left them alive through tests; list such orphans at each cut's end

## History
- 2026-11-16 b8: created from the test-audit skill
- 2026-11-16 b38: Sources line from the test-audit ledger
- 2026-11-16 b40: Sources line from Google's Sensenmann post
- 2026-11-16 b40: Sources line from the dead-code slash-command post
