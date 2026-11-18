---
name: Predicting outcomes from prefixes cut eval steps with small rank error
kind: finding
attached_to:
  - {to: early-stop-pays-above-break-even, as: evidence+}
---
Halting runs on predicted outcome saved 13-26% of steps and 33-44% of input tokens, with mean per-agent resolve-rate error of 0.9-2 pp and Spearman rho 0.959-0.994 across held-out agents.

## Sources
- notes/items/arxiv-org-abs-2609-02783.md: EarlyEval, leave-one-agent-out over about 21k labelled trajectories; the note infers from the code that savings are replayed over recorded runs, not live; aimed at relative comparison, not headline scores

## History
- 2026-11-17 b77: created from EarlyEval
- 2026-11-17 b132: Sources line added from the EarlyEval repository note
- 2026-11-18 f-b132: inphotoo__earlyeval line removed (verifier b132, log 18255): the same result of the same work is counted twice
