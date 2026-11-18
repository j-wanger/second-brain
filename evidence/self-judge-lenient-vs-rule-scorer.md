---
name: A same-model judge scored far higher than a rule scorer
kind: finding
attached_to:
  - {to: independent-verifier, as: evidence+}
---
On the same 20 outputs, a judge using the answering model gave mean 0.8295 against a rule scorer's 0.2061, with only moderate rank correlation (Spearman 0.5629253270104634).

## Sources
- sources/repos/lanshi17__APC.md: experiments/apcbench/real_judge_agreement_financial.json, spearman 0.5629253270104634; one task, one model, marked non-independent

## History
- 2026-11-18 b138: created from the APC repo study
