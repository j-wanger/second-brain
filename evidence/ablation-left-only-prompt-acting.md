---
name: In a defense ablation only the prompt addendum was acting
kind: finding
attached_to:
  - {to: ablation-ladder, as: evidence+}
---
In a coding-agent defense ablation, removing only the security prompt addendum returned three evals to about base rates (42.9, 36.7, 88.9% vs base 32.6, 41.2, 88.9%; full harness 23.2, 21.0, 12.0%); the other interventions could not act there.

## Sources
- sources/repos/kenneth-ge__claybuddy.md: ABLATIONS.md; guardrails fired 0 times on two evals and the classifier blocked 0; ablation arms of 30-117 samples, authors treat sub-10-point gaps as noise

## History
- 2026-11-18 b135: created from the ClayBuddy repo study; the gain came from the prompt, not the tools named
