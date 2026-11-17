---
name: Stop repeats once the credible interval is narrow enough
kind: technique
attached_to:
  - {to: stop-repeats-on-the-decision, as: technique}
---
After each trial, compute a posterior credible interval (default 97%) for the score and stop when its width falls below a threshold, with one threshold per item (epochs) and one per model-task group (items).

## Sources
- notes/items/arxiv-org-abs-2608-14425.md: Section 2.1 and Appendix A.1.1 of the optstop paper; live mode uses inspect_ai's early-stop hook, post-hoc mode replays a finished run
- notes/items/icml-cc-virtual-2026-74528.md: workshop poster of the same paper; default delta 0.05; the binary interval is drawn from 10,000 Monte Carlo samples, not closed form

## History
- 2026-11-17 b77: created from the Bayesian optimal-stopping paper
- 2026-11-17 b77: Sources line from the ICML workshop poster note on the same paper
