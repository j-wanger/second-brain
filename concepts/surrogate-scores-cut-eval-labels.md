---
name: "A corrected cheap surrogate can cut the labels an eval needs"
aliases: [prediction-powered inference, PPI, active evaluation, label-efficient eval]
kind: pattern
parent: small-gaps-need-intervals
theme: evaluation
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: subset-stratified-by-past-outcome, type: overlaps, why: "shared: both cut what a full eval costs and fill gaps with predictions; differs: that one predicts unseen items from item behaviour on past models, this one corrects a surrogate with random gold labels"}
  - {to: stop-repeats-on-the-decision, type: overlaps, why: "shared: both stop labelling once an interval or test is settled; differs: this one cuts labels with a corrected surrogate, that one prices the stop rule itself"}
---
Applied to evals where true labels are costly: a cheap surrogate, such as a judge, corrected with credible labels on a suitable sample, can save labels. Savings and interval validity depend on the correction and the method's assumptions.

## Implementations
- notes/items/icml-cc-virtual-2026-80000.md: CELEUS scores a pool with an untrained small model, labels items in proportion to label-free proxies of surrogate error, and corrects with an inverse-probability-weighted residual
- bound: notes/items/icml-cc-virtual-2026-80000.md: needs a large i.i.d. pool, about 3,000 or more labels to reach width 0.05; the authors note fewer labels does not always mean less compute
- notes/items/arxiv-org-abs-2301-09633.md: prediction-powered inference adds the mean gold-minus-prediction residual on a small random gold set to the prediction mean; validity assumes only that the gold set is a random sample
- notes/items/arxiv-org-abs-2301-09633.md: gold labels chosen by hand, such as grading only the interesting cases, break validity (the case to avoid, unmeasured)
- notes/items/arxiv-org-abs-2301-09633.md: give any model-judged metric a random gold-graded subset and a measured bias term, which also guards against the judge silently drifting (unmeasured)
- bound: notes/items/arxiv-org-abs-2301-09633.md: with tens of items the gain over gold-only intervals is small; it scales with the unlabelled-to-gold ratio and judge-gold correlation (inferred from the variance formula)
- sources/repos/aangelopoulos__ppi_py.md: ppi_py library realizes it for means, medians and regression coefficients, aimed at LLM-judge grades plus a few human labels

## History
- 2026-11-17 b78: created from CELEUS (ICML 2026 workshop); no idea covered cutting eval labels with a corrected surrogate, so new as a child of small-gaps-need-intervals, which it serves by reaching an interval more cheaply
- 2026-11-17 b78: refined with prediction-powered inference (Science 2023), the general case of CELEUS; statement reworded to name random gold sampling and a judge, since targeted sampling is CELEUS's variant; ppi-mean-with-tuned-weight and ppi-budget-planner (technique), ppi-intervals-held-coverage (evidence+) attached
- 2026-11-17 b78: overlaps relation from the new idea anchor-subset-predicts-full-eval
- 2026-11-17 b110: refined with ppi_py repo study (another implementation)
- 2026-11-23 b177: model-severity-labels-skewed-low (evidence+) attached from ReviewBench; statement unchanged
- 2026-11-27 evaluation closeout: statement and display name revised per evaluation/6 (sources/owner/2026-11-27-walkthrough-evaluation-6-uncertainty-and-evidence.md; review/evaluation-6-idea-rewordings-2026-11-27.md); Atlas recording at the evaluation theme closeout.
