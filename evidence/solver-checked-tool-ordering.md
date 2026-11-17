---
name: Check each proposed tool call against ordering rules with a solver
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
---
Write ordering rules with Before, After, Seq, Forall and Exists over the tool-call trace, reading past outputs and live state via read-only owner functions. Before each call, a solver must show a compliant future exists, else it is rejected.

## Sources
- notes/items/arxiv-org-abs-2512-23738.md: Agent-C, sec. 5; in practice one precondition per tool; a solver timeout also rejects (inferred from Algorithm 2)

## History
- 2026-11-17 b74: created from Agent-C
