---
name: Hash the tree without lifecycle metadata, and attach a receipt
kind: technique
attached_to:
  - {to: bind-check-to-hash, as: technique}
---
Hash the source tree with lifecycle metadata excluded, so writing evidence does not change its own binding. Each evidence record carries the hashes, a command-set hash and a receipt: command, cwd, exit code, output digest. Self-report never counts.

## Sources
- notes/items/arxiv-org-abs-2607-14890.md: Sec. 3, Eq. 1-2; records are also signed, a defence against forgery

## History
- 2026-11-16 b65: created from the Proof-or-Stop evidence-gated loop paper
