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
