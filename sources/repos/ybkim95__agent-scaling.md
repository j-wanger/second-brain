---
repo: ybkim95__agent-scaling
url: https://github.com/ybkim95/agent-scaling
commit: 8673d6a8d5a764a07b08e4283492380d80257223
studied: 2026-11-16
files_read: [README.md, CHANGELOG.md, REPRODUCTION.md, run_conf/agent/multi-agent-independent.yaml, agent_scaling/agents/multiagent_centralized.py, agent_scaling/agents/multiagent_decentralized.py, agent_scaling/agents/multiagent_independent.py, scripts/architecture_selection_eval.py, scripts/threshold_sign_match.py, scripts/error_amplification_analysis.py, scripts/extended_mixed_effects_6benchmarks.py]
---
Code and analysis scripts for "Capable language models can outgrow the benefits of collaboration" (Nature Machine Intelligence 2026; arXiv "Towards a science of scaling agent systems"): one single-agent and four multi-agent architectures (independent, centralized, decentralized, hybrid) run across six agentic benchmarks and nine models, 260 configurations, with a mixed-effects model predicting performance from capability and coordination metrics.

## Items

### 1. idea: Multi-agent coordination pays off less as the base model gets stronger; pick the architecture from the single-agent baseline rather than defaulting to more agents
file: `README.md`
> A framework for studying scaling behaviors of LLM-based single-agent and multi-agent systems on complex reasoning tasks. Code release accompanying [*Capable language models can outgrow the benefits of collaboration*](https://doi.org/10.1038/s42256-026-01268-y), published in *Nature Machine Intelligence* in 2026.

### 2. finding: When single-agent performance is at least 0.45, the best of four multi-agent architectures does worse than the single agent; the sign matches in 15 of 16 SWE-bench Verified and Terminal-Bench pairs, but only 40 of 52 pairs across all benchmarks at the best cut-off (0.41)
file: `scripts/threshold_sign_match.py`
>   * gain  = (best of the four multi-agent architectures) - P_SA
>   * the threshold predicts a negative gain when P_SA >= 0.45 and a positive gain
>     otherwise
>   * a configuration matches when sign(gain) agrees with the prediction.
> With this definition the match is 15 of 16.
file: `scripts/threshold_sign_match.py`
>     print(f"  maximising threshold {', '.join(f'{t:.2f}' for t in argmax)} "
>           f"at {top} of 52, and 0.40 gives {counts[0.40]} of 52")
>     assert argmax == [0.41] and top == 40, (argmax, top)
file: `CHANGELOG.md`
> `--sensitivity` reports the rate on both gain endpoints, the best of the four multi-agent architectures (15 of 16 over 0.41-0.45, 14 of 16 at 0.40) and their mean (13 of 16 over the same range), and asserts each.
limits: 16 pairs (2 benchmarks x 8 models) for the headline rate; on the mean-of-four endpoint it is 13 of 16; the 52-pair cut-off is computed on the same data ("descriptive"); 0.40 gives 39 of 52.

### 3. finding: Predicting the best architecture for an unseen (benchmark, model) pair with the fitted scaling model is right in 31 of 52 choice sets (ACI metric, measured single-agent supplied) vs 22 for always-single-agent, 22 for the benchmark-mean rule, and a 0.2538 chance rate
file: `scripts/architecture_selection_eval.py`
> Unit of holdout. A choice set is one (benchmark, model) pair and its five
> architectures. There are 52 such sets (4 benchmarks x 9 models + 2 benchmarks x
> 8 models). Each set is held out in turn and Equation 1 is refitted on the
> remaining 51 sets (255 rows).
file: `scripts/architecture_selection_eval.py`
>     A1 = score_selection(full, sets, measured_sa=True, strict=False, col="pred_aci")
file: `scripts/architecture_selection_eval.py`
>     BM = score_selection(full, sets, measured_sa=False, strict=False, col="pred_bm")
file: `scripts/architecture_selection_eval.py`
>     ALWAYS = score_always_single(full, sets)
file: `scripts/architecture_selection_eval.py`
>             "A1": (31, 0.0379), "A2": (21, 0.0508), "A3": (26, 0.0379),
>             "BM": (22, 0.0562),
>             "P1": (23, 0.0535), "P2": (22, 0.0717), "P3": (19, 0.0535),
>             "RULE": (27, 0.0489), "ALWAYS": (22, 0.0960),
file: `scripts/architecture_selection_eval.py`
>         assert abs(RND["chance_ties_credited"] - 0.2538) < 5e-4
limits: the script states "This is a conditional evaluation, not one in which every feature is free of held-out measurement: the architecture-level coordination summaries are trace-derived and are held fixed at their published values throughout"; ties credited; with all five options predicted (A2) it is 21 of 52; Intelligence Index specification (P1) 23 of 52.

### 4. finding: Coordination overhead relative to a single agent is 17.2x for independent agents, 7.8x decentralized, 5.1x hybrid and 4.4x centralized (trace-level error amplification)
file: `scripts/error_amplification_analysis.py`
> TRACE_AE = {
>     "multi-agent-independent":   17.2,
>     "multi-agent-decentralized":  7.8,
>     "multi-agent-centralized":    4.4,
>     "multi-agent-hybrid":         5.1,
> }
file: `scripts/error_amplification_analysis.py`
>       They measure the ratio of coordination overhead tokens
>       (re-planning turns, failed-tool retries, inter-agent error messages)
>       relative to the single-agent baseline, normalized per successful task.
>       These are architecture-level constants estimated once from a sample of
>       traced runs; they are not per-model or per-dataset statistics.
limits: values are hardcoded in the script, taken from the paper's Table 4, not recomputed by released code; "estimated once from a sample of traced runs"; architecture-level, not per model or dataset.

### 5. finding: A mixed-effects model on capability, tool count, agent count and coordination metrics explains performance with R2_train = 0.463 and R2_CV = 0.373 (0.413 with the Agentic Capability Index) over 260 configurations; the v2.1.3 scripts did not reproduce this
file: `CHANGELOG.md`
> Both now exclude those rows and analyse the 260 configurations reported in the article; the published regression values (R2_train = 0.463, R2_CV = 0.373, ACI R2_CV = 0.413) reproduce with this release and did not with v2.1.3.
file: `scripts/extended_mixed_effects_6benchmarks.py`
> FORMULA = """performance ~ intelligence_centered + intelligence_sq_centered + log_tools + log_agents +
limits: v2.1.3 (the tag cited in the manuscript) included ten out-of-sample gemini-3-flash-preview rows and is superseded by v2.2.x for analysis; 6 benchmarks x 5 architectures x 8-9 models.

### 6. technique: Decentralized architecture: d rounds of peer debate where each agent sees all peer answers untruncated, then majority vote over final answers with a first-answer tie-break
file: `agent_scaling/agents/multiagent_decentralized.py`
>     1. Round 1: each of N agents independently produces a candidate answer.
>     2. Rounds 2..d: each agent receives the FULL set of peer responses from the
>        previous round (no truncation) and is asked to critique / refine / replace
>        its own answer.
>     3. Consensus aggregation: majority vote over the final-round answers; the
>        deterministic tie-break is the first-submitted answer that matches.

### 7. technique: Independent architecture as an ablation control: N agents run in parallel and a synthesis_only aggregator concatenates outputs with no voting, isolating parallelism from coordination
file: `agent_scaling/agents/multiagent_independent.py`
> The synthesis_only aggregator concatenates sub-agent outputs without
> cross-validation or majority voting; the aggregator performs no analytical
> comparison of responses, so any performance differences arise purely from
> parallel exploration rather than error correction.
