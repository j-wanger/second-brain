---
name: Estimate power by simulating the exact test
aliases: [simulated power, Type-M and Type-S estimates]
kind: technique
attached_to:
  - {to: small-gaps-need-intervals, as: technique}
---
Write a generative process for the data under an assumed effect, sample many datasets, run the exact test you will use, and count the share significant with the right sign. Type-M and Type-S errors come from the significant runs.

## Sources
- notes/items/arxiv-org-abs-2010-06595.md: Card et al., Section 2 and Appendix B; compute_power() draws 2x2 tables and runs McNemar, about 25 lines
- sources/repos/dallascard__NLP-power-analysis.md: accuracy.ipynb builds a 2x2 joint-correctness table from baseline accuracy, delta and agreement, draws multinomial test sets and runs McNemar on each

## History
- 2026-11-16 b7: created from With Little Power Comes Great Responsibility
- 2026-11-17 b121: Sources line from the NLP power-analysis repo
