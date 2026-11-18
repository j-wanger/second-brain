---
name: Promote a rule to gating by precision re-derived independently
kind: technique
attached_to:
  - {to: checks-judged-by-action, as: technique}
---
A rule may gate only at 97% precision or better on at least 50 findings, each finding re-derived by a separate check written without the rule's code; a decidable filesystem fact may also gate.

## Sources
- notes/items/gh-redhat-community-ai-tools-harness-eval.md: tier axis in docs/rule-taxonomy.md; the evidence repo returns 404, so the precision claims are unverified

## History
- 2026-11-16 b47: created from the harness-eval study
- 2026-11-18 b152: Sources line from the harness-eval repo study
- 2026-11-18 f-b152: verifier b152 (log 20271): the same repository's same claim is already cited on this item: notes/items/gh-redhat-community-ai-tools-harness-eval.md already cites the same docs/rule-taxonomy.md tier axis; redhat-community-ai-tools__harness-eval line removed; statement unchanged
