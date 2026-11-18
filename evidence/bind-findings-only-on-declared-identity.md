---
name: Bind a review finding to an earlier one only on declared identity
kind: technique
attached_to:
  - {to: approximate-toward-the-cheap-error, as: technique}
---
Give each review concern a stable ID across rounds. Bind a new report to an existing ID only when the reviewer names that ID or a discriminator frozen at first sight (8 hex over case-folded, token-sorted text) matches exactly.

## Sources
- sources/repos/nirecom__agents.md: docs/architecture/concern-ledger.md, bin/lib/concern-ledger/core.sh; a reworded restatement deliberately does not match

## History
- 2026-11-18 b144: created from the nirecom/agents repo
