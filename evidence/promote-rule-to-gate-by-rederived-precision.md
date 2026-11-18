---
name: Promote a rule to gating by precision re-derived independently
kind: technique
attached_to:
  - {to: checks-judged-by-action, as: technique}
---
A rule may gate only at 97% precision or better on at least 50 findings, each finding re-derived by a separate check written without the rule's code; a decidable filesystem fact may also gate.

## Sources
- notes/items/gh-redhat-community-ai-tools-harness-eval.md: tier axis in docs/rule-taxonomy.md; the evidence repo returns 404, so the precision claims are unverified
- sources/repos/redhat-community-ai-tools__harness-eval.md: repo study: docs/rule-taxonomy.md also requires a consequence review; fewer findings with zero false positives stay provisional (unmeasured)

## History
- 2026-11-16 b47: created from the harness-eval study
- 2026-11-18 b152: Sources line from the harness-eval repo study
