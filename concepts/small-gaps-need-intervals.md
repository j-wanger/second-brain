---
name: Report run-to-run spread before ranking
aliases: [confidence intervals, repeated runs, noise floor]
kind: principle
parent: null
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: no-weighted-composite-score, type: supports, why: "per-class scores shrink each sample, so spread matters more"}
  - {to: report-repeat-success, type: overlaps, why: "shared: both need repeated runs of each task; differs: here repeats measure noise in a comparison, there repeat success on one task is the quantity reported"}
---
Run repeats or compute intervals and report the spread with each score. On a few hundred items, gaps of a few points are often noise, and a ranking without spread cannot tell.

## Implementations
- notes/items/arxiv-org-abs-2605-20926.md: MemConflict ranks systems on about 200 static queries with no confidence intervals (the case to avoid)
- notes/items/arxiv-org-abs-2605-14678.md: pi-Bench runs each model three times and reports standard deviations, mostly under 2 points
- notes/items/arxiv-org-abs-2607-10608.md: Compliance Trap pairs every memory run with a same-seed no-memory run and reports sign-flip permutation tests and paired bootstrap CIs
- notes/items/arxiv-org-abs-2607-27080.md: MemSecBench runs each case once and calls its rates descriptive (the honest version of the gap)
- notes/items/arxiv-org-abs-2411-00640.md, notes/items/anthropic-com-research-statistical-approach-to-model-evals.md: Adding Error Bars to Evals treats questions as a sample and gives standard errors, clustered and paired forms, and sample-size planning
- notes/items/arxiv-org-abs-2610-34577.md: Rethinking Verification compares 17 designs on small subsets without intervals, while one gain ranged from -1.2 to +19.0 across models (the case to avoid)
- notes/items/danluu-com-agentic-testing.md: Dan Luu runs about 80 runs per cell and shows 50% bootstrap intervals beside cost
- notes/items/arxiv-org-abs-2406-10229.md: ten seeds; their spread is the noise floor
- +19 more like these: notes/items/arxiv-org-abs-2611-03434.md (avoid); notes/items/gh-algorithmicsuperintelligence-openevolve.md (unseeded model); notes/items/gh-affaan-m-ecc.md (n=2 gain claim; avoid); notes/items/arxiv-org-abs-2505-22954.md; notes/items/gh-jennyzzt-dgm.md; notes/items/arxiv-org-abs-2010-06595.md; notes/items/mill-build-org-blog-4-flaky-tests-html.md (single runs; avoid); notes/items/arxiv-org-abs-2609-17394.md (one run per cell is unstable); notes/items/gh-gepa-ai-gepa.md (3-5 examples; avoid); notes/items/gh-humanlayer-advanced-context-engineering-for-coding-agents-blob-main-benchmark.md (one run per setting; avoid); notes/items/arxiv-org-abs-2108-13264.md (rliable); notes/items/gh-langfuse-langfuse.md (no significance test; avoid); notes/items/gh-mishraashmit0025-lgtm-agent-eval-harness.md; notes/items/gh-proteus-evolve-proteus.md (single seed; avoid); notes/items/arxiv-org-abs-2610-36774.md (avoid); notes/items/gh-cooperbench-cooperbench.md (one-seed ablation; avoid); notes/items/gh-facebookresearch-testgeneval.md; notes/items/github-blog-2026-01-14-reviewbench-an-open-benchmark-for-ai-code-review.md (mean of three runs); notes/items/gh-actions-runner-images-issues-8755.md
- notes/items/arxiv-org-abs-2408-08435.md: ARC search scored designs on 20 questions, so many reported discoveries may be noise; read no single-generation win as real (the note's inference)

## History
- 2026-11-15 b3: created from MemConflict, with pi-Bench as the positive case
- 2026-11-15 b3: refined with the Compliance Trap; statement unchanged; pairing on task and seed as the way to get tight intervals
- 2026-11-15 b3: refined with MemSecBench; statement unchanged
- 2026-11-16 s2: hub review v2 applied (signed off): hub misleading-scores
- 2026-11-16 b4: refined with Adding Error Bars to Evals; statement unchanged; clustered-standard-errors, paired-difference-comparison and power-before-running attached
- 2026-11-16 b4: refined with Rethinking Verification in Agent Harnesses; statement unchanged; per-model spread as large as the mean effect
- 2026-11-16 b4: refined with Dan Luu's agentic testing post; statement unchanged
- 2026-11-16 b6: refined with Darwin Godel Machine; statement unchanged
- 2026-11-16 b7: refined with With Little Power Comes Great Responsibility; statement unchanged; claimed-wins-below-detectable-effect, power-by-simulation, discordant-items-test and underpowered-is-no-verdict attached; the DGM line folded into the count
- 2026-11-16 b7: refined with Li Haoyi's flaky tests post; statement unchanged
- 2026-11-16 b7: refined with the SWE-bench convergence audit; statement unchanged; effective-size-per-comparison, leaderboard-top-cannot-be-ordered, frontier-solves-nest, report-tiers-not-ranks and grow-suite-with-discordant-tasks attached
- 2026-11-16 b8: refined with GEPA; statement unchanged
- 2026-11-16 b9: harness-pass-rates-indistinguishable (evidence+) and exact-sign-flip-no-worse-test (technique) attached from g-harness-evals; statement unchanged
- 2026-11-16 b9: published-scores-above-reruns (evidence+) attached from AI Agents That Matter; statement unchanged
- 2026-11-16 b9: run-cost-varies-2x (evidence+) attached from the agent token consumption paper; statement unchanged
- 2026-11-16 b10: run-agreement-under-nine-in-ten (evidence+) attached from the harness-evolution study; statement unchanged
- 2026-11-16 b10: evidence attached from the reasoning-cost study; statement unchanged
- 2026-11-16 b12: temperature-zero-answers-flip (evidence+) attached; statement unchanged
- 2026-11-16 b12: child zero-count-bounds-the-rate created; statement unchanged
- 2026-11-16 b13: overlaps relation to report-repeat-success added (tau-bench); statement unchanged
- 2026-11-16 b14: effort-change-flipped-by-model (evidence+) attached from the SlopCodeBench post; statement unchanged
- 2026-11-16 b14: refined with the SlopCodeBench post (counted line); statement unchanged
- 2026-11-16 b14: first-attempt-and-twin-runs (technique) attached from OpenQodex; statement unchanged
- 2026-11-16 b15: small-n-lift-retracted (evidence+) attached from veriker admit-only-what-rederives; statement unchanged
- 2026-11-16 b15: reproduce-flake-under-load gained a Sources line from Kong's flaky-test post; statement unchanged
- 2026-11-16 b15: same-task-peer-ratio (technique) attached from Parsimony; statement unchanged
- 2026-11-16 b15: self-vs-self-noise-floor gained a Sources line from Apple's flaky-test ranking paper; statement unchanged
- 2026-11-16 b15: refined with Anthropic's statistical-evals post (added to the Adding Error Bars line); clustered-standard-errors, power-before-running, paired-difference-comparison and underpowered-is-no-verdict gained Sources lines; statement unchanged
- 2026-11-16 b15: refined with Deep RL at the Edge of the Statistical Precipice (counted line); few-run-rankings-flipped (evidence+), stratified-bootstrap-over-runs and interquartile-mean-aggregate (techniques) attached; self-vs-self-noise-floor gained a Sources line; statement unchanged
- 2026-11-16 b16: throttling-exposes-hidden-flakes (evidence+) and flake-by-rate-test-against-baseline (technique) attached from the computational-resources flaky-test study; statement unchanged
- 2026-11-16 b16: refined with the benchmark-variance study; seed-spread-below-item-interval and item-subsets-raise-variance (evidence+), analytic-accuracy-interval (technique) attached; statement unchanged
- 2026-11-16 b16: api-scores-move-between-reruns (evidence+) and prediction-interval-stopping-rule (technique) attached from the benchmark-nondeterminism study; statement unchanged
- 2026-11-16 b16: seed-spread-on-coding-agent-runs (evidence+) attached from SWE-rebench; statement unchanged
- 2026-11-16 f-b15: headroom-check-before-power-run (technique) attached, moved from preregister-runs-keep-failures (verifier b15: it sits beside power-before-running); statement unchanged
- 2026-11-16 b18: identical-rerun-flipped-nine-percent (evidence+) attached from the act-context study; statement unchanged
- 2026-11-16 b18: repeat-runs-forty-effective-tasks (evidence+) attached from Token Reduction Is Not Cost Reduction; statement unchanged
- 2026-11-16 b18: single-run-lead-shrank-with-repeats (evidence+) attached from Engineering Reliable Coding Agents; statement unchanged
- 2026-11-16 b18: pair-only-identical-setups (technique) attached from Engineering Reliable Coding Agents; statement unchanged
- 2026-11-16 b18: sign-flip-over-items (technique) attached from DreamBench-SWE; statement unchanged
- 2026-11-16 b18: vendor-harness-no-measurable-gain (evidence+) attached from Harness or Model?; statement unchanged
- 2026-11-16 b18: harness-swap-flips-like-rerun (evidence+) and replicate-split-direction (technique) attached from What Does a Harness Buy?; statement unchanged
- 2026-11-16 b18: flips-to-reverse-margin (technique) attached from Re-executing Coding-Agent Evaluations; statement unchanged
- 2026-11-16 f-b17: count-per-task-when-seeds-share-noise (technique) attached from Code Isn't Memory (verifier b17 missed item); statement unchanged
- 2026-11-16 b20: neighbour-systems-indistinguishable (evidence+) attached from the LoCoMo audit post; statement unchanged
- 2026-11-16 b20: refined with ECC; fact-forcing-gate-unconfirmed (evidence+) attached and Sources line on discordant-items-test; statement unchanged
- 2026-11-16 b20: refined with OpenEvolve; statement unchanged
- 2026-11-16 b20: Sources line on self-vs-self-noise-floor from the signal-and-noise repo; statement unchanged
- 2026-11-16 f-b19: prompt-compression-gain-model-specific (evidence+) attached, moved from select-changes-with-the-deployed-agent (verifier b19); statement unchanged
- 2026-11-16 b21: ported-search-gain-within-noise (evidence+) attached from Reef; statement unchanged
- 2026-11-16 b21: DGM repo study added to the counted DGM entry (one run per task, no statistics); statement unchanged
- 2026-11-16 b22: almost-stochastic-order, verdict-carries-its-counts and exact-power-table-before-runs (technique) attached from deep-significance; statement unchanged
- 2026-11-16 b22: hash-sampling-repeats-subsets (technique) attached from Langfuse; refined with Langfuse (counted line); statement unchanged
- 2026-11-16 b22: one counted-line gloss shortened for room, content kept; statement unchanged
- 2026-11-16 b22: keep-newest-unless-clearly-worse (technique) attached from SICA; statement unchanged
- 2026-11-16 b22: refined with lgtm-agent-eval-harness (counted line); statement unchanged
- 2026-11-16 b23: refined with Proteus (counted line); one gloss shortened for room; statement unchanged
- 2026-11-16 b23: same-seed-agent-scores-differ-by-method (evidence+) attached from RSIHub; statement unchanged
- 2026-11-16 b23: zero-unreachable-task-deltas (technique), identical-arms-differ-at-temp-zero and per-task-attribution-needs-forty-trials (evidence+) attached from cap-evolve; statement unchanged
- 2026-11-16 f-b22: Langfuse counted-line entry marked as the case to avoid (verifier b22, log 2704); statement unchanged
- 2026-11-16 f-b22: other Implementations glosses tightened to fit the body cap after the verifier b22 marks; no source dropped; statement unchanged
- 2026-11-16 b24: failure-history-mostly-flakes (evidence+) attached from Test Impact Analysis; statement unchanged
- 2026-11-16 b25: batch-variance-drives-temperature-zero-drift (evidence+) attached and a Sources line on self-vs-self-noise-floor, from Thinking Machines' nondeterminism post; statement unchanged
- 2026-11-16 b25: vary-noise-sources-across-repeats placed as child; data-sampling-largest-noise-source, split-noise-is-binomial, single-run-comparison-error-rates (evidence+), significant-and-meaningful-win (technique) attached and a Sources line on power-before-running, from Accounting for Variance in ML Benchmarks; statement unchanged
- 2026-11-16 b25: Sources line on api-scores-move-between-reruns from LLMorpheus; statement unchanged
- 2026-11-16 m-b23: trimmed after merging parallel lanes; 13 lines counted
- 2026-11-16 b27: refined with the batched GEPA paper; statement unchanged
- 2026-11-16 b27: refined with the CooperBench repo; statement unchanged
- 2026-11-16 b27: refined with the TestGenEval repo; statement unchanged
- 2026-11-16 b29: refined with ReviewBench (counted line); statement unchanged
- 2026-11-16 b30: few-tasks-detect-only-huge-effects (evidence+) attached from the two-agent context-file ablation; statement unchanged
- 2026-11-16 b30: memory-null-within-run-spread (evidence+) attached from MemUse; statement unchanged
- 2026-11-16 m-b27: trimmed after merging parallel lanes
- 2026-11-16 b31: replay-mrr-gain-within-noise (evidence+) attached from Entire's agentic-search post; statement unchanged
- 2026-11-16 b32: unique-coverage-score-tracks-coverage (evidence+) attached from MultiFileTest; statement unchanged
- 2026-11-16 b34: Implementations line from CLEO, the case to avoid (counted in the overflow); statement unchanged
- 2026-11-16 m-b31: CLEO counted entry marked as the case to avoid, as its b34 log line says; statement unchanged
- 2026-11-16 b35: rare-flakes-many-failed-builds and stress-rerun-exposed-known-flakes (evidence+) attached from the flaky-test survey; statement unchanged
- 2026-11-16 b35: refined with the runner-images C: drive issue (counted line, path only for room); statement unchanged
- 2026-11-16 b39: same-machine-ab-for-speed (technique) and ci-run-variance-exceeds-speed-gain (evidence+) attached from the pip Windows CI post; statement unchanged
- 2026-11-16 b39: two-runs-paired-bootstrap-not-measured (technique) attached from the Kodus recall post; statement unchanged
- 2026-11-16 b39: provider-errors-rose-by-time-of-day (evidence+) attached from the pi post; statement unchanged
- 2026-11-16 b41: refined with ADAS; proposer-reads-score-intervals (technique) attached; statement unchanged
- 2026-11-16 b43: evidence attached from CR-Bench-v2; statement unchanged
- 2026-11-16 b52: evidence attached from AgentSWE; statement unchanged
