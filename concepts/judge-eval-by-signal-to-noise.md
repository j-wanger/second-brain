---
name: "Judge an eval's power to distinguish options by spread against rerun noise"
aliases: [benchmark signal-to-noise ratio, decision accuracy]
kind: principle
parent: small-gaps-need-intervals
theme: evaluation
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: "search-on-denser-proxy", type: "supports", why: "a valid continuous score can raise the ratio, so a denser metric can decide more often"}
---
Applied to choosing an eval to distinguish options: assess relevant differences against measurement variation. Improve useful signal without discarding important cases or changing the outcome measured; all-pass regression or safety checks can serve their purpose.

## Implementations
- bound: notes/items/arxiv-org-abs-2505-15055.md: with tens of examinees, a four-parameter-per-item fit is badly underdetermined; simple per-item statistics are the usable form (unmeasured)
- notes/items/arxiv-org-abs-2508-13144.md: Signal and Noise rates benchmarks by this ratio and checks it against how often small-scale rankings hold at scale
- notes/items/gh-allenai-signal-and-noise.md: the code computes signal as the largest pairwise gap of mean scores over their mean and noise as one candidate's spread over its last checkpoints; another file uses the std of means; with a handful of variants one lucky one sets the max gap, so use it as a warning, not a selection rule (inferred)
- notes/items/gh-gair-nlp-openswe.md: items every compared variant passes or every variant fails give no discordant cells; keep the band where variants can differ (inferred)
- notes/items/gh-anthropics-skills.md: skill-creator's analyzer flags assertions that pass in both arms as non-discriminating, and flags high-variance evals (unmeasured)
- notes/items/anthropic-com-engineering-multi-agent-research-system.md: evaluation started with about 20 real queries because early effect sizes were large (unmeasured)
- notes/items/arxiv-org-abs-2602-16763.md: the saturation study recommends larger or harder sets, per-subskill results and confidence intervals, rotating hidden subsets or refreshing pools, and retirement criteria written at design time (unmeasured)
- sources/repos/Arize-ai__phoenix.md: the phoenix-evals anti-patterns list keeps capability evals at 50-80% pass, since a 100% pass rate gives no signal (unmeasured)
- +7 more like these: notes/items/arxiv-org-abs-2508-13144.md; notes/items/arxiv-org-abs-2505-15055.md; sources/repos/allenai__signal-and-noise.md; sources/repos/anthropics__skills.md; sources/repos/evaleval__benchmark-saturation.md; sources/repos/hyang0129__onlycodes.md; sources/repos/langchain-ai__deepagents.md
- notes/items/arxiv-org-abs-2508-13144.md: with only a few compared variants, measure spread by standard deviation or mean pairwise gap, not the maximum gap one outlier sets (inferred)
- notes/items/arxiv-org-abs-2505-15055.md: PSN-IRT judges each item by fitted difficulty, discriminability, guessing and feasibility, and ranks with the most informative items
- sources/repos/allenai__signal-and-noise.md: signal is the largest pairwise gap over the mean score, noise one model's checkpoint spread over its mean, taken from the final 30 (or 5 per mix) checkpoints; a config pins the high-ratio subtasks it keeps (unmeasured here)
- sources/repos/anthropics__skills.md: the analyzer reads each assertion across configurations: passing both ways does not measure the skill, failing only with it shows harm, high variance shows flakiness (unmeasured)
- sources/repos/evaleval__benchmark-saturation.md: the analyzer calls a benchmark saturated when its top models cluster within evaluation uncertainty, judged by the top-to-fifth gap over its standard error, not by absolute score (unmeasured)
- sources/repos/hyang0129__onlycodes.md: a proposed arm-collapse gate checks that the compared arms produce different tool-call sequences before a full task suite is built, after both arms fell into one workflow (unmeasured)
- sources/repos/langchain-ai__deepagents.md: an eval subset tiers tasks by a reference model's pass rate over 3 rollouts, keeps the intermittent ones where models separate and weights toward hard ones for headroom; re-tiered as models change (unmeasured)

## History
- 2026-11-16 b16: created from Signal and Noise, as a child of small-gaps-need-intervals: it adds that the ratio of spread to noise, not noise alone, decides whether an eval can rank
- 2026-11-16 b20: refined with the signal-and-noise repo; drop-flaky-items-from-selection-split (technique) attached and Sources lines on decision-accuracy-pair-order and continuous-metric-raises-snr; statement unchanged
- 2026-11-16 b23: run-disagreement-rate and split-half-rank-agreement (technique) attached from agentstats; statement unchanged
- 2026-11-16 b25: batch-invariant-kernels (technique) attached from Thinking Machines' nondeterminism post; statement unchanged
- 2026-11-16 b25: agentic-mutants-spread-models (evidence+) and self-play-difficulty-filter (technique) attached from SWE-Mutation; statement unchanged
- 2026-11-16 b26: refined with PSN-IRT; fit-item-response-model (technique), high-information-items-rank-better and discriminability-only-items-flat (evidence+) attached; statement unchanged
- 2026-11-16 b28: refined with OpenSWE; statement unchanged
- 2026-11-16 f-b26: PSN-IRT bound line removed (verifier b26, log 3246): the limit is on the four-parameter fitting technique, not on the idea; moved to a Sources line on fit-item-response-model; statement unchanged
- 2026-11-16 b31: refined with anthropics/skills; statement unchanged
- 2026-11-16 b35: anchored-scorer-cut-variance (evidence+) attached from Factory's linters post; statement unchanged
- 2026-11-16 f-b41: refined with the multi-agent research system post, moved from the dropped finding twenty-queries-while-effects-large (verifier b41, log 5588); statement unchanged
- 2026-11-16 b54: partial-credit-sign-test (technique) attached from Same Model, Different Harness; statement unchanged
- 2026-11-17 b74: swe-bench-170-unsolved-by-all attached as evidence+ from the SWE-bench Verified patch audit; statement unchanged
- 2026-11-17 b75: evidence attached from the SERA paper; statement unchanged
- 2026-11-17 b76: refined with the benchmark saturation study; statement unchanged
- 2026-11-17 b79: mislabeled-items-rarely-picked (evidence+) attached from Fluid Benchmarking; statement unchanged
- 2026-11-17 b79: most-tasks-always-pass-or-fail and weak-effects-show-in-mid-band (evidence+) attached from the issue-resolution difficulty paper; statement unchanged
- 2026-11-17 f-b76: saturation-bins-unstable detached and dropped (verifier b76, log 11721); statement unchanged
- 2026-11-17 b88: refined with the Phoenix repo; statement unchanged
- 2026-11-17 b95: calibrate-tasks-to-solver-band (technique) attached from the Reef repo study; statement unchanged
- 2026-11-17 b112: refined with the signal-and-noise repo study; statement unchanged
- 2026-11-17 b114: Implementations line from the anthropics/skills repo study; statement unchanged
- 2026-11-17 b124: refined with the benchmark-saturation repo study; statement unchanged
- 2026-11-17 b131: Implementations line from the onlycodes repo study; most-instances-unanimous-across-arms attached
- 2026-11-18 b137: refined with the deepagents repo study; statement unchanged
- 2026-11-22 s: first 8 Implementations lines chosen by scripts/showcase.py (one per source, measured first) and a +N more index added; no line text changed
- 2026-11-27 evaluation closeout: statement and display name revised per evaluation/6 (sources/owner/2026-11-27-walkthrough-evaluation-6-uncertainty-and-evidence.md; review/evaluation-6-idea-rewordings-2026-11-27.md); READ record (2026-11-16T21:01:53.375Z) unchanged; relation why (to search-on-denser-proxy) revised per evaluation/6 (sources/owner/2026-11-27-walkthrough-evaluation-6-uncertainty-and-evidence.md; review/evaluation-6-metadata-2026-11-27.json); Atlas recording at the evaluation theme closeout.
