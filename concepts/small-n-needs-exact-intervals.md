---
name: "Small evals need intervals that fit the data, with assumptions stated"
aliases: [Wilson over CLT, Beta posterior interval]
kind: principle
parent: small-gaps-need-intervals
theme: evaluation
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: small-gaps-need-intervals, type: overlaps, why: "shared: the usual interval fails at the edge, collapsing to zero width at 0 of N; differs: that idea gives the bound for a zero count, this one an interval for any count on few items"}
---
Applied to small evals of binary outcomes: mean plus or minus 1.96 standard errors can be too narrow, especially at zero or full success. Choose a method fitting the metric, dependence and stopping, such as Wilson or Beta-posterior, stating assumptions.

## Implementations
- notes/items/arxiv-org-abs-2503-01747.md: Bowyer et al. show by simulation that CLT and bootstrap intervals under-cover at small N, and give Bayesian versions for paired, clustered and F1 cases
- notes/items/gh-anthropics-skills.md: skill-creator reports mean and standard deviation over a few runs with no significance test; with 3 runs and pass rates near 0 or 1 this misleads (the note's judgment; the case to avoid)
- notes/items/gh-mohsenhariri-scorio.md: scorio's Bayes@N adds a Dirichlet(+1) pseudo-count per question and gives posterior mean and sigma in closed form; the note warns the uniform prior shrinks scores toward the middle at small N, so report raw counts beside it (unmeasured)
- notes/items/gh-sambowyer-bayes-evals.md: bayes_evals, the companion library to Bowyer et al., gives closed-form Beta(k+1, n-k+1) intervals and Bayesian paired comparisons for small binary eval tables

## History
- 2026-11-16 b16: created from Bowyer et al. on small-eval error bars, as a child of small-gaps-need-intervals: it adds that the common interval itself fails at small N
- 2026-11-16 b31: refined with anthropics/skills; statement unchanged
- 2026-11-16 b48: refined with Tenki's per-bug reviewer benchmark; statement unchanged
- 2026-11-16 f-b48: Tenki line moved to the parent small-gaps-need-intervals (verifier b48, log 7186); statement unchanged
- 2026-11-17 b68: refined with scorio; statement unchanged
- 2026-11-16 b69: refined with the bayes_evals repo; statement unchanged
- 2026-11-18 b153: Implementations line from the bayes_evals repo study; statement unchanged
- 2026-11-18 f-b153: verifier b153 (log 20431): a second study of one repository is not a second source (verifier precedent, f-b144); the idea already holds bayes_evals as the companion library to Bowyer et al; sambowyer__bayes_evals line removed; statement unchanged
- 2026-11-27 p: owner accepted proposal small-n-needs-exact-intervals@evaluation-walkthrough-2026-11-27; statement replaced
- 2026-11-27 evaluation closeout: display name revised per evaluation/6 (sources/owner/2026-11-27-walkthrough-evaluation-6-uncertainty-and-evidence.md; review/evaluation-6-idea-rewordings-2026-11-27.md) after the accepted rewording was pulled.
