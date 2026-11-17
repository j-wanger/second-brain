---
name: Report cost beside accuracy, against cheap baselines
aliases: [cost-controlled comparison, Pareto frontier of cost and accuracy]
kind: principle
parent: null
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: ablation-ladder, type: overlaps, why: "shared: extra compute can pass for a feature's gain; differs: this keeps cost as a reported axis of every comparison, not one rung of an ablation"}
---
Report what each agent costs beside its accuracy, and compare it with simple baselines given the same budget. A higher score may come only from more calls, and cost can differ far more than accuracy.

## Implementations
- notes/items/arxiv-org-abs-2407-01502.md: AI Agents That Matter plots mean dollar cost against accuracy over five runs and keeps the agents no other beats on both
- notes/items/arxiv-org-abs-2610-36584.md: Req2Test-Bench reports cost per kill-complete test; cost varied about 30-fold while adequacy did not follow it
- notes/items/arxiv-org-abs-2607-03691.md: the harness-evolution study scores each release on tokens, turns and tool calls beside resolve rate; a search-tool rewrite kept resolve rate flat while raising tokens 52%
- notes/items/arxiv-org-abs-2610-36952.md: a reasoning-cost study reports thinking tokens (median per run, mean over five runs) beside paired accuracy for code generation and bug fixing
- notes/items/arxiv-org-abs-2606-29914.md: MemDelta records each memory arm's write-path cost (ingest time, calls, dollars) beside accuracy and uses matched instances for costly arms
- notes/items/arxiv-org-abs-2607-12161.md: judges compression tools only by paired end-to-end billed cost at equal success; ratio framings inverted verdicts on small subsets
- notes/items/konghq-com-blog-engineering-how-we-used-agentic-ai-to-fix-kong-gateways-flakiest.md: reports 12 of 15 flaky tests fixed beside 4 to 5 hours and 100k to 200k tokens each, but no dollar cost or baseline (self-report)
- +10 more like these: notes/items/anthropic-com-engineering-building-c-compiler.md; notes/items/harnesstax-github-io.md; notes/items/arxiv-org-abs-2610-03675.md (score per dollar); notes/items/arxiv-org-abs-2610-36114.md (extra work first); notes/items/arxiv-org-abs-2611-07238.md (waste apart from bill); notes/items/gh-maximerobeyns-self-improving-coding-agent.md; notes/items/gh-openai-symphony.md; notes/items/martinfowler-com-articles-rise-test-impact-analysis-html.md (given hardware, run all tests; unmeasured); notes/items/anthropic-com-engineering-building-effective-agents.md (voting scored on efficiency, inferred); notes/items/arxiv-org-abs-2611-09802.md (dead-path calls beside flat pass rate)
- +1 more from lanes b39-b42 (listed without their own line): notes/items/arxiv-org-abs-2608-28281.md (race a fixed restatement arm)
- notes/items/alexitc-com-blog-2026-11-02-trading-speed-for-correctness-with-claude.md: per-task review gates cost 30 to 120 minutes per PR, with no defect count or token cost (the case to avoid, unmeasured)
- notes/items/arxiv-org-abs-2306-09896.md: self-repair is judged against resampling at matched pass@k, where k counts every program and repair drawn
- notes/items/arxiv-org-abs-2610-14808.md: a k-run variant must be compared with a single run at equal tokens, or the comparison rewards spend rather than the method (the note's rule, unmeasured)
- notes/items/gh-obra-superpowers.md: models assigned by role, with a mid-tier floor for reviewers because cheap models take 2-3x the turns (stated without method or sample)
- notes/items/arxiv-org-abs-2608-01347.md: the efficiency target is cost per successful task, set by the trajectory (turns, tool calls, retries) that prompt, effort and harness produce together, not token count
- notes/items/arxiv-org-abs-2608-01347.md: keep task quality as the gate and let billed cost and tool calls only break ties between variants that tie on quality (the note's suggestion, unmeasured)
- notes/items/openai-com-index-better-prompt-caching-for-gpt-6.md: cache writes cost 1.25x input for 30 minutes and 2.5x for 12 hours, reads 0.1x, so a ledger treating cached tokens as cheap input undercounts write cost

## History
- 2026-11-16 b9: created from AI Agents That Matter; partial overlap with ablation-ladder (extra compute as a confound); simple-loops-match-complex-agents and joint-cost-search-cuts-cost attached; cost-per-correct-result also attached
- 2026-11-16 b9: run-cost-varies-2x and failing-runs-spend-more (evidence+) attached from the agent token consumption paper; statement unchanged
- 2026-11-16 b10: refined with the harness-evolution study; harness-releases-raise-tokens-not-resolve (evidence+) and normalize-per-task-deviation (technique) attached; statement unchanged
- 2026-11-16 b10: refined with the reasoning-cost study; reasoning-gain-small-at-cost, longer-trace-not-better and half-trace-kept-accuracy (evidence+) attached; statement unchanged
- 2026-11-16 b10: reranker-gain-at-300x-latency (evidence+) attached from BEIR; statement unchanged
- 2026-11-16 b11: refined with MemDelta; statement unchanged; verbatim-rag-matches-memory-systems attached
- 2026-11-16 b11: token-shares-mislead-on-dollars attached from Tokenomics; statement unchanged
- 2026-11-16 b11: static-test-selection-against-run-all attached; statement unchanged
- 2026-11-16 b12: refined with Building effective agents; statement unchanged
- 2026-11-16 b13: matched-compute-claim-unverified (evidence+) attached; statement unchanged
- 2026-11-16 b14: test-feedback-raised-pass-at-high-cost (evidence+) attached from Commit0; statement unchanged
- 2026-11-16 b14: effort-change-flipped-by-model (evidence+) attached from the SlopCodeBench post; statement unchanged
- 2026-11-16 b14: cheapest-run-passed-more (evidence+) attached from the SlopCodeBench post; statement unchanged
- 2026-11-16 b15: refined with Kong's flaky-test post; statement unchanged
- 2026-11-16 b16: coverage-grows-with-samples and cheap-samples-beat-one-strong (evidence+), pass-at-k-estimator (technique) attached from Large Language Monkeys; statement unchanged
- 2026-11-16 b16: mean-and-pass-at-5-diverge (evidence+) attached from SWE-rebench; statement unchanged
- 2026-11-16 b16: cost-split-by-outcome (technique) attached from SWE-Effi; statement unchanged
- 2026-11-16 b16: priciest-rarely-on-frontier (evidence+) attached from the Holistic Agent Leaderboard; statement unchanged
- 2026-11-16 b18: refined with Token Reduction Is Not Cost Reduction; token-cuts-raised-billed-cost, cache-was-most-of-the-bill, compression-lengthened-the-run (evidence+) and efficiency-report-fields (technique) attached; statement unchanged
- 2026-11-16 b18: refined with FrugalEvo; budget-aware-auc (technique) and frugal-search-beat-baselines-per-dollar (evidence+) attached; statement unchanged
- 2026-11-16 b18: step-accuracy-not-loop-success (evidence+) attached from System1-Arena; statement unchanged
- 2026-11-16 b19: refined with the tool-output delivery-loss paper (counted line; tail glosses shortened for room); statement unchanged
- 2026-11-16 b20: refined with How Do AI Agents Waste Your Money; waste-varies-by-task-and-harness and pruned-waste-kept-solve-rate (evidence+) attached; statement unchanged
- 2026-11-16 b21: efficiency-win-needs-both-pass (technique) attached from dsh-soul; statement unchanged
- 2026-11-16 b22: refined with SICA (counted line); statement unchanged
- 2026-11-16 b22: refined with Symphony (counted line); statement unchanged
- 2026-11-16 b24: refined with Test Impact Analysis (counted line); voting gloss shortened for room, content kept; statement unchanged
- 2026-11-16 b27: sample-one-trial-replay-witness (technique) attached from TestJack; statement unchanged
- 2026-11-16 b30: cost-warning-changed-process (evidence+) attached from the two-agent context-file ablation; statement unchanged
- 2026-11-16 b30: tokens-to-success (technique) attached from the LSP-versus-grep study; statement unchanged
- 2026-11-16 b30: cache-credited-input (technique) attached from Skill Blocks; statement unchanged
- 2026-11-16 b30: orchestration-sign-by-model-habit and budget-match-closed-little-gap (evidence+) attached from Same Context, Different Agents; statement unchanged
- 2026-11-16 b30: failed-runs-overspend (evidence+) attached from TokenEconomizer; statement unchanged
- 2026-11-16 b31: no-hint-cases-for-model-downgrade (technique) attached from Gas Town; statement unchanged
- 2026-11-16 b32: refined with HarnessTax (counted line); harness-moved-cost-more-than-success and personal-config-tax (evidence+), geometric-mean-cost-ratio (technique) attached; statement unchanged
- 2026-11-16 b32: nearby-dependency-test-selection (evidence+) attached from the Google SWE book ch. 23; statement unchanged
- 2026-11-16 b32: refined with the C compiler post (counted line); statement unchanged
- 2026-11-16 b32: predictive-test-selection (technique) and selection-halved-cost-at-high-recall (evidence+) attached; statement unchanged
- 2026-11-16 b32: conclusion-first-filter-faster (evidence+) attached from BitsAI-CR; statement unchanged
- 2026-11-16 b34: Implementations line from the stale instruction files study (counted in the overflow); statement unchanged
- 2026-11-16 f-b27: sample-one-trial-replay-witness detached and moved to measure-checker-on-a-panel (verifier b27, log 3444); statement unchanged
- 2026-11-16 f-b30: failed-runs-overspend merged into failing-runs-spend-more, already evidence+ here (verifier b30, log 3926); statement unchanged
- 2026-11-16 m-b31: trimmed after merging parallel lanes
- 2026-11-16 b35: reverse-dependency-test-selection (technique) attached from the TAP paper; statement unchanged
- 2026-11-16 b35: dropping-few-requirements-cut-far-more and reduction-algorithm-barely-matters (evidence+) attached from the test-suite reduction trade-offs paper; statement unchanged
- 2026-11-16 b35: dynamic-selection-time-vs-run-all (evidence+) attached from the Ekstazi paper; statement unchanged
- 2026-11-16 b36: harnessed-reviewer-sixth-of-tokens (evidence+) attached from the ocr repo; statement unchanged
- 2026-11-16 b36: edit-time-guard-no-gain-over-prose (evidence+) attached from pi-warden; statement unchanged
- 2026-11-16 b36: outcome-classed-from-repo-state (technique) attached from gh-aw; statement unchanged
- 2026-11-16 b38: selection-caught-all-saved-little (evidence+) attached from siftwise; statement unchanged
- 2026-11-16 b38: reorder-before-deselect (technique) attached from pytest-testmon; statement unchanged
- 2026-11-16 b40: transition-prediction-recall-vs-random (evidence+) and selector-recall-against-random-same-size (technique) attached from Google's speculative testing paper; statement unchanged
- 2026-11-16 b40: read-set-selection-ran-few-tests (evidence+) attached from Stripe's selective test execution post; statement unchanged
- 2026-11-16 b40: equalize-retrieval-scope (technique) attached from Memory Tax; statement unchanged
- 2026-11-16 b42: refined with the runtime-controller benchmark (counted line); statement unchanged
- 2026-11-16 m-b39: restored 1 Implementations lines that a lane collapsed into count lines under the old cap; 1 lane count line(s) merged into one
- 2026-11-16 b44: exploration-share-as-context-measure (technique) attached from the each::labs post; statement unchanged
- 2026-11-16 f-b39: local-selection-orders-ci-decides (technique) attached, moved from measure-checker-on-a-panel (verifier b39, log 5458); statement unchanged
- 2026-11-16 f-b39: select-before-merge-revert-after (technique) attached from the Mill post (verifier b39, log 5525); statement unchanged
- 2026-11-16 f-b41: refined with the speed-for-correctness post, moved from the dropped finding review-gate-cost-without-defect-count (verifier b41, log 5564); statement unchanged
- 2026-11-16 b49: Implementations line, self-repair-modest-at-equal-budget and bootstrap-budget-curves from Is Self-Repair a Silver Bullet; statement unchanged
- 2026-11-16 b49: Implementations line from Agentless; statement unchanged
- 2026-11-16 b50: refined with SWE Context Bench; context-reuse-selection-mattered (evidence+) attached; statement unchanged
- 2026-11-16 b51: blocking-test-runs-saved-cost-unevenly (evidence+) attached from To Run or Not to Run; statement unchanged
- 2026-11-16 b51: in-loop-oracle-tripled-time (evidence+) attached from Building to the Test; statement unchanged
- 2026-11-16 b51: browser-tool-raised-cost-not-reliability (evidence+) attached from the reasoning-effort study; statement unchanged
- 2026-11-16 b52: evidence attached from ParallACT; statement unchanged
- 2026-11-16 b54: in-task-tools-beat-offline-search (evidence+) attached from Live-SWE-agent; statement unchanged
- 2026-11-16 b54: harness-lifted-cheap-model-only and cheaper-tier-slower-wall-time (evidence+) attached from Are Harnesses Worth the Cost?; statement unchanged
- 2026-11-16 b54: effort-beat-addon-harnesses (evidence+) attached from Surge AI's harness benchmark; statement unchanged
- 2026-11-16 b54: execution-state-layer-raised-resolve (evidence+) attached from Ledger; statement unchanged
- 2026-11-16 b54: control-died-cheaper (evidence+) attached from Same Model, Different Harness; statement unchanged
- 2026-11-16 f-b49: Agentless no-loop-pipeline line removed (verifier b49, log 7358): the note's plan, held as a project applies line; statement unchanged
- 2026-11-16 f-b50: SWE Context Bench line removed (verifier b50, log 7510): duplicate of the attached finding context-reuse-selection-mattered; statement unchanged
- 2026-11-16 b56: refined with Testuary; merged-suites-cost-four-times-tokens attached; statement unchanged
- 2026-11-16 b57: refined with Superpowers; statement unchanged
- 2026-11-16 b59: refined with the prompt-induced waste benchmark; statement unchanged
- 2026-11-16 f-b57: superpowers line removed (verifier b57, log 8728): assigning model tiers by role does not report cost beside accuracy; moved to small-model-for-narrow-helpers; statement unchanged
- 2026-11-16 b66: refined with OpenAI's GPT-6 prompt caching guide; statement unchanged
