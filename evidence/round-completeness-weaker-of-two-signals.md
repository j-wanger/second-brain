---
name: Resolve a dropped concern only after a complete round
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
Label each review round complete, partial or absent by the weaker of the reviewer's account of its run and how much of its report parsed. A dropped concern resolves only after complete rounds; otherwise it stays open as stale.

## Sources
- sources/repos/nirecom__agents.md: docs/architecture/concern-ledger.md, bin/lib/concern-ledger/reduce.sh

## History
- 2026-11-18 b144: created from the nirecom/agents repo
