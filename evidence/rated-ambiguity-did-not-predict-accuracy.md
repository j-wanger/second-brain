---
status: dropped
dropped_why: "verifier b79, log 12168: a null on 10 requirements with one model rater cannot tell a poor rater from no effect and compares no divergence method"
name: Model-rated requirement ambiguity did not predict oracle accuracy
kind: finding
attached_to:
  - {to: find-ambiguity-by-divergent-readings, as: evidence+}
---
A model's 1-5 ratings of each requirement's ambiguity and technicality showed no correlation with the accuracy of oracles written from it; every confidence interval included zero, on 10 requirements with no rater agreement check.

## Sources
- notes/items/arxiv-org-abs-2607-10277.md: Section 4.7, ChatGPT 5.1 as rater; too weak to rule out an effect

## History
- 2026-11-17 b79: created from the business-requirements oracle pilot
- 2026-11-17 f-b79: dropped (verifier b79, log 12168: a null on 10 requirements with one model rater cannot tell a poor rater from no effect and compares no divergence method)
