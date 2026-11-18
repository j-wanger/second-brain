---
name: Canonicalize tool input once, before every guard policy runs
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
---
Normalize an agent's tool input at the guard engine before any policy runs, so every policy is protected: collapse whitespace outside quotes, load the content of an executed script file for inspection, and resolve symlinks to their targets.

## Sources
- sources/repos/eqtylab__cupcake.md: preprocessing modules answering bypasses found in a security audit (TOB-2, TOB-4)

## History
- 2026-11-17 b123: created from the cupcake repo study
