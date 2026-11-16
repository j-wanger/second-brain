---
merged_into: audit-judge-against-humans
name: Validate a judge on a held-out label split, and again after changes
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Validate each model judge on 50-100 human labels split 75/25 into iteration and holdout sets, report precision and recall with FAIL as the positive class, run pairwise judges in both orders, and revalidate when the rubric, model or agent changes.

## Sources
- notes/items/arize-com-resources-agent-evals-from-traces.md: Arize's tutorial, step 8; unmeasured

## History
- 2026-11-16 b15: created from Arize's agent-evals tutorial
- 2026-11-16 f-b15: merged into audit-judge-against-humans (verifier b15: the same technique, created only because of the word cap)
