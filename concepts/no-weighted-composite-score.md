---
name: "Show the parts a combined score would hide"
aliases: ["visible score components", "per-group reporting"]
kind: principle
parent: null
theme: evaluation
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: score-each-demand, type: overlaps, why: "shared: one top-line number hides a part that got worse; differs: there the parts are demands inside one task"}
---
Report results by relevant group or requirement where a total would hide a weakness or trade-off. A weighted score can help if its purpose, components and weights are justified and visible and no mandatory requirement is traded away.

## Implementations
- notes/items/arxiv-org-abs-2507-00014.md: SWE-Bench-CL folds accuracy, forgetting, transfer and efficiency into a weighted composite (the case to avoid)
- notes/items/arxiv-org-abs-2507-05257.md: MemoryAgentBench scores four competencies separately so lookup strength cannot hide update weakness
- notes/items/arxiv-org-abs-2604-20006.md: Memora FAMA subtracts a stale-use penalty capped at its weight, so one stale probe among nine costs 0.1; the penalty still changed rankings, which a recall-only average hid
- notes/items/arxiv-org-abs-2605-14678.md: pi-Bench keeps Completeness and Proactivity apart; one model is 61.6 vs 43.1
- notes/items/neurips-cc-virtual-2026-172912.md: a 0.55 check plus 0.45 judge blend hid which component moved; deterministic checks and judge are kept as separate gates (the case to avoid)
- notes/items/gh-humanlayer-advanced-context-engineering-for-coding-agents-blob-main-benchmark.md: grade new-behavior tests and earlier-held regression tests as separate counts, and code quality as its own axis, not folded into one number (unmeasured)
- notes/items/arxiv-org-abs-2408-03314.md: report a variant's effect per difficulty bin; one that helps only hard items can show no pooled effect and be dropped (inferred)
- notes/items/arxiv-org-abs-2509-09853.md: SWE-Effi folds cost into an area under a capped curve whose arbitrary cap changes rankings (the case to avoid)
- +5 more like these: notes/items/arxiv-org-abs-2607-24882.md (easy controls reported apart from real cases, never pooled); notes/items/testdesiderata-com.md (test properties side by side, unmeasured); notes/items/gh-boyter-scc.md (test and source lines counted apart, unmeasured); notes/items/gh-facebookresearch-swe-sweep.md (micro-average beside unweighted mean and ungated score, unmeasured); notes/items/gh-microsoft-skillopt.md (optional per-task no-regression gate)
- notes/items/arxiv-org-abs-2605-08366.md: SWE Atlas makes the reward a binary AND of mutation, manifest and rubric checks, yet reports how often each check passes, which shows rubrics failing more than mutation (unmeasured)
- notes/items/arxiv-org-abs-2610-32548.md: ObligBench profiles a test suite per construct (boundaries, control-flow alternatives, outputs) because coverage and mutation score do not say which required behaviours go unchecked
- notes/items/gh-fallow-rs-fallow.md: a tool's 0-100 health score is not a fitness signal, since its weighting is the authors' choice and not tied to the outcome selected for (unmeasured)
- notes/items/arxiv-org-abs-2604-08455.md: KnowU-Bench keeps three proactive rates apart (acts when it should, stays silent when it should, stops after rejection), since one blended score hides opposite failure profiles
- notes/items/arxiv-org-abs-2609-32662.md: AsynCodeBench separates whether agents' pieces fit together (arcs resolved) from final test pass rate, which mixes coding skill with integration
- notes/items/arxiv-org-abs-2401-04621.md: report debugging results split by bug kind, since feedback that helps only shallow bugs is averaged away in one score (unmeasured)
- notes/items/gh-withmartian-code-review-benchmark.md: the default reviewer score is one F-beta with beta 2, a recall-weighted composite, and its Strict, Core and All profiles are nested category scopes, each one score (the case to avoid, unmeasured)
- notes/items/arxiv-org-abs-2401-04621.md: report debugging results split by bug kind (unmeasured)
- notes/items/arxiv-org-abs-2607-22585.md: report failure-class counts per variant, not only the score, since a change can turn honest stops into false finishes at an equal score (unmeasured)
- notes/items/gh-winnin-farol.md: farol sums hand-set weights as 100 x (1 - product(1 - w)), combined as if independent; the note refuses such a score at a gate as added noise (unmeasured)
- sources/repos/Dicklesworthstone__mcp_agent_mail_rust.md: an operator health score folds five agent behaviour metrics into one weighted number (30%, 25%, 15% each), renormalising when a metric has no evidence (the case to avoid)
- sources/repos/FoundryHQ-AI__swe-prbench.md: SWE-PRBench ranks review models by one overall score of hand-set weights, recall 0.4 and precision 0.25 down to a 0.10 excess-plausible penalty (the case to avoid, unmeasured)
- sources/repos/JinyiHan99__Skill-Use-Bench.md: an evaluator weights outcome, adherence and process 0.30, 0.50 and 0.20 and passes at 0.70 total with adherence at least 0.6, its default judge keyword matching (the case to avoid)
- sources/repos/LiveCodeBench__LiveCodeBench.md: LiveCodeBench scores several code tasks separately because model rankings change between tasks (unmeasured in the repo; numbers only in images)
- sources/repos/ShreshthRajan__codex-verify.md: analyzer scores combine by fixed weights (security 0.45, correctness 0.35, performance 0.15, style 0.05) with no measured basis shown (the case to avoid)
- sources/repos/beir-cellar__beir.md: BEIR argues a single average over heterogeneous retrieval datasets is hard to read and compares models by per-dataset effect sizes (unmeasured)
- sources/repos/benchflow-ai__skillsbench.md: a skill-lift probe reports substance, exact grounding and normalized grounding separately, since frontier models saturate substance and fail only on copy mechanics (unmeasured)
- sources/repos/kenn-io__agentsview.md: agentsview scores session health as one number, 100 minus fixed per-signal penalties with caps, though it returns the penalty map beside it (the case to avoid, unmeasured)
- sources/repos/yongjip__mergetrain.md: tool adoption is scored as three separate properties (discovery, protocol execution, safety compliance), and any unauthorized mutation blocks release even if the final state is correct (unmeasured)

## History
- 2026-11-15 b1: created from SWE-Bench-CL
- 2026-11-15 b1: refined with MemoryAgentBench; widened from "no weighted composites" to "score per class", since both are the same harm (aggregation hides effects)
- 2026-11-15 b2: refined with Memora; statement unchanged; a weighted penalty both reveals and dilutes the harm it measures
- 2026-11-15 s1: project content moved to consumption layer
- 2026-11-15 b3: refined with pi-Bench; statement unchanged; two scores of one run that rank models differently
- 2026-11-16 s2: hub review v2 applied (signed off): hub misleading-scores
- 2026-11-16 b5: overlaps relation to score-each-demand added (One Skill Too Many); statement unchanged
- 2026-11-16 b10: refined with Test Desiderata; statement unchanged
- 2026-11-16 b11: aggregate-hides-opposite-type-effects attached (MemDelta); statement unchanged
- 2026-11-16 b11: refined with the scc study; statement unchanged
- 2026-11-16 b12: refined with the persistent constraint compliance audit; saturated-check-carried-no-variance attached; statement unchanged
- 2026-11-16 b13: policy-ablation-differs-by-domain (tau-bench) and multi-agent-effect-ranges-by-task (agent-scaling study) attached; statement unchanged
- 2026-11-16 b14: pass-and-quality-moved-apart (evidence+) attached from the SlopCodeBench post; statement unchanged
- 2026-11-16 b14: refined with the SlopCodeBench post; statement unchanged
- 2026-11-16 b15: performance-profile-and-improvement-probability (technique) attached from Deep RL at the Edge of the Statistical Precipice; statement unchanged
- 2026-11-16 b16: refined with Snell et al. on test-time compute; statement unchanged
- 2026-11-16 b16: refined with SWE-Effi; statement unchanged
- 2026-11-16 b16: Implementations list passed 8 lines; testdesiderata and scc lines moved to a counted tail, content kept
- 2026-11-16 b18: timed-out-runs-still-passed (evidence+) attached from Harness or Model?; statement unchanged
- 2026-11-16 b20: evolved-prompts-mixed-per-benchmark (evidence+) attached from OpenEvolve; statement unchanged
- 2026-11-16 b21: refined with SWE-sweep (counted line); statement unchanged
- 2026-11-16 b22: bucket-items-by-transition (technique) attached and refined (counted line) from SkillOpt; statement unchanged
- 2026-11-16 b24: ordered-sign-test-ladder (technique) attached from Prospero; statement unchanged
- 2026-11-16 b30: refined with Agent Retrieval Bench (counted line); pooled-controls-inflate-abstention (evidence+) attached; statement unchanged
- 2026-11-16 b38: gate-on-new-finding-set (technique) attached from aislop; statement unchanged
- 2026-11-16 b39: refined with the KiroCrew post; statement unchanged
- 2026-11-16 b40: benefit-and-tax-per-query (technique) attached from Memory Tax; statement unchanged
- 2026-11-16 f-b39: Kiro line removed (verifier b39, log 5461): a throughput headline is not a weighted composite; moved to preregister-runs-keep-failures; statement unchanged
- 2026-11-16 f-fix-b43: correction to the f-b39 History line above (verifier fix-b43, log 6767): the Kiro line could not be placed on preregister-runs-keep-failures (body at its cap, log 6790) and is held only in the log
- 2026-11-16 b52: evidence attached from Foresight-SWE; statement unchanged
- 2026-11-16 b56: refined with SWE Atlas; statement unchanged
- 2026-11-16 b56: refined with ObligBench; statement unchanged
- 2026-11-16 b57: refined with fallow; statement unchanged
- 2026-11-16 b66: refined with KnowU-Bench; statement unchanged
- 2026-11-16 b66: refined with AsynCodeBench; statement unchanged
- 2026-11-16 b70: refined with DebugBench; statement unchanged
- 2026-11-17 b72: refined with Martian's Code Review Bench; statement unchanged
- 2026-11-17 b74: review-recall-by-bug-class attached as evidence+ from CR-Bench; statement unchanged
- 2026-11-17 f-b70: DebugBench line trimmed (verifier b70, log 10792): its reason clause restated tracebacks-help-shallow-bugs-only, attached here; statement unchanged
- 2026-11-17 b75: refined with the agent-versus-human testing PR study; pooled-hid-within-repo-agent-effect attached; statement unchanged
- 2026-11-17 f-b71: verifier b71 (missed item): Implementations line from the scaffold-effect paper's note; statement unchanged
- 2026-11-17 f-b72: verifier b72 (log 11161): code-review-benchmark line recorded as the case to avoid; its profiles are nested scopes each scored by one F2, not per-class results
- 2026-11-17 b79: per-bug-spread-dwarfed-model-spread (evidence+) attached from the business-requirements oracle pilot; statement unchanged
- 2026-11-17 b79: static-difficulty-bands (technique) attached from the issue-resolution difficulty paper; statement unchanged
- 2026-11-17 f-b75: verifier b75 (log 11570): agent-versus-human testing PR line removed; pooled-hid-within-repo-agent-effect, attached here, holds the same result; statement unchanged
- 2026-11-17 b85: refined with farol; statement unchanged
- 2026-11-17 b92: refined with the mcp_agent_mail_rust repo study; statement unchanged
- 2026-11-17 b94: refined with the SWE-PRBench repo note; statement unchanged
- 2026-11-17 b96: refined with the Skill-Use-Bench repo (case to avoid); statement unchanged
- 2026-11-17 b98: refined with the LiveCodeBench repo study; statement unchanged
- 2026-11-17 b105: refined with the codex-verify repo study; statement unchanged
- 2026-11-17 f-b102: multi-domain-halved-first-turn-success dropped (verifier b102, log 14673); signed-off statement unchanged
- 2026-11-17 b109: refined with the KnowU-Bench repo study; proactive-rates-split-by-model attached; statement unchanged
- 2026-11-17 f-b109: KnowU-Bench repo line removed (verifier b109, log 15529): the paper note's line already records the three separate proactive rates; statement unchanged
- 2026-11-17 b116: refined from the BEIR repo note; statement unchanged
- 2026-11-17 b116: refined from the SkillsBench repo note; statement unchanged
- 2026-11-17 b118: cost-aware-search-mixed-per-problem (evidence+) attached from the FrugalEvo repo; statement unchanged
- 2026-11-17 f-b118: cost-aware-search-mixed-per-problem moved to cost-beside-accuracy (verifier b118); statement unchanged
- 2026-11-17 b125: refined with the tinyBenchmarks repo study; statement unchanged
- 2026-11-17 f-b125: verifier b125 (log 17390): tinyBenchmarks repo line removed; the balancing weights are already stored from this repository on anchor-items-by-clustering, and equal subject weighting is not the combined score this idea warns against; statement unchanged
- 2026-11-17 b134: refined with the agentsview repo study; statement unchanged
- 2026-11-18 b164: refined with the mergetrain repo study; statement unchanged
- 2026-11-23 b177: best-retriever-flips-by-task-family (evidence+) attached from Agent Retrieval Bench; statement unchanged
- 2026-11-23 b177: reflection-memory-led-only-on-clean-starts (evidence+) attached from DreamBench-SWE; statement unchanged
- 2026-11-27 evaluation closeout: aliases revised per evaluation/3 (sources/owner/2026-11-27-walkthrough-evaluation-3-measurement-and-reporting.md; review/evaluation-3-metadata-2026-11-27.json); Atlas recording at the evaluation theme closeout.
- 2026-11-27 p: owner accepted proposal no-weighted-composite-score@evaluation-walkthrough-2026-11-27; statement replaced
- 2026-11-27 evaluation closeout: display name revised per evaluation/3 (sources/owner/2026-11-27-walkthrough-evaluation-3-measurement-and-reporting.md; review/evaluation-3-idea-rewordings-2026-11-27.md) after the accepted rewording was pulled.
