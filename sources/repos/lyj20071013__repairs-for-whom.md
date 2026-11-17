---
repo: lyj20071013__repairs-for-whom
url: https://github.com/lyj20071013/repairs-for-whom
commit: d563564dd14458d934d4bbcffbdaa67676b86e8f
studied: 2026-11-16
files_read: [README.md, manuscript/example_paper.tex, framework/repair_eval/evaluate.py]
---
Paper code and data ("Repairs for Whom?") measuring how much deployment value is lost when candidate repairs for a failed LLM agent trajectory are scored by an evaluator (greedy replay, stronger model, oracle, LLM judge) other than the agent that will execute them, on gridworld, ALFWorld and WebShop.

## Items

### 1. idea: Verify a candidate fix for a failed agent run with the same executor (model, prompt, decoding) that will run it; repair labels and benchmarks should name the executor that defines them.
file: `manuscript/example_paper.tex`
> Which repair is best depends on who executes it. Evaluators that substitute for the deployed executor---greedy replay, environment oracles, LLM judges, and stronger models---choose repairs that cost the deployed agent real value.
file: `manuscript/example_paper.tex`
> An executor is more than a model name: it comprises the model weights, the prompt and history protocol, the decoding parameters, and the rules for handling invalid actions.

### 2. finding: Against selection with the deployed agent's own rollouts, greedy replay loses 0.13 (ALFWorld success) and 0.06 (WebShop reward); selecting with Qwen2.5-14B rollouts for a Qwen2.5-7B agent loses 0.25 and 0.07.
file: `manuscript/example_paper.tex`
> On failures not screened for repair value, pre-specified tests show that greedy replay loses 0.13 in expected net success gain in ALFWorld and 0.06 in net reward in WebShop, relative to selection with the deployed agent's own rollouts. At an equal rollout budget, selecting repairs for Qwen2.5-7B with Qwen2.5-14B rollouts loses 0.25 in ALFWorld and 0.07 in WebShop
file: `README.md`
> Total: **240 failures, 6,071 candidate repairs and 6,791 branches including original actions**.
limits: two deployed agents (Qwen2.5-7B-Instruct, Llama-3.1-8B-Instruct), three text environments, single-step repairs within fixed candidate sets; 60 failed trajectories per pool; 90% intervals, Holm-corrected pre-specified tests; the analysis plan's dates "are not a claim of an independently timestamped public preregistration"; historical H1 0.07447 vs rerun 0.07122 both retained.

### 3. finding: More rollouts of a mismatched executor close the gap slowly: twenty 14B rollouts per candidate reach 0.63, equal to one deployed-7B rollout (0.63), versus 0.82 for five 7B rollouts, at 31--39 times the GPU time.
file: `manuscript/example_paper.tex`
> The 14B model's selections improve from 0.38 with one rollout to 0.63 [0.56, 0.71] with twenty, about the value of selecting with a single deployed-agent rollout per candidate (0.63), and below the deployed agent's greedy replay (0.69) or five of its rollouts (0.82). On the same A800 GPU, twenty 14B rollouts per candidate cost 31--39 times the GPU time of that one-rollout selection and six to eight times that of the five-rollout one.
limits: unscreened 7B ALFWorld pool; the budget curves "differ from the primary analysis by at most 0.005 because the two analyses use different random streams for cross-fitting".

### 4. finding: Published acceptance rules (2-of-3 replays succeed, single-replay flip) lose 0.23--0.43 even on the deployed agent's own rollouts; an LLM judge reading the log loses 0.53 in ALFWorld, and the deployed model as judge loses 0.74.
file: `manuscript/example_paper.tex`
> do not rank the interventions they accept, and many accepted repairs succeeded by chance (losses 0.23--0.43)
file: `manuscript/example_paper.tex`
>     Reasoning judge & 0.06 [$-$0.00, 0.13] & 0.53 [0.41, 0.66] \\
file: `manuscript/example_paper.tex`
>     Deployed model as judge & 0.59 [0.48, 0.70] & 0.74 [0.64, 0.83] \\
limits: screened pools (34 gridworld, 30 ALFWorld trajectories), bias-corrected 90% intervals; screened pools "condition on failures in which some single-step repair helps".

### 5. finding: Repair-location labels depend on the scoring executor: 14B rollouts agree with the deployed agent's best repair position in 32% of ALFWorld trajectories vs 62% between two halves of the deployed agent's own rollouts; method rankings correlate at Kendall tau 0.51.
file: `manuscript/example_paper.tex`
> In ALFWorld, the position chosen by the 14B model's rollouts agrees with the deployed agent's in 32\% [26, 38] of trajectories and Qwen3.8-flash's in 29\% [25, 34], against 62\% [51, 72] between two disjoint halves of the deployed agent's own rollouts
file: `manuscript/example_paper.tex`
> (Kendall $\tau=0.51$ and 0.46; gridworld 0.77 and 0.60), and each executor ranks first the method that uses its own rollouts, which ranks 12th and 14th under 7B scoring.
limits: exploratory; screened pools; 17 selection methods.

### 6. finding: Screening candidates with a privileged signal (planner action) then spending deployed-agent rollouts only on survivors comes within 0.009 of full matched selection using 19% of its rollouts in ALFWorld, but fails in WebShop where the privileged action is best in only 29% / 20% of trajectories.
file: `manuscript/example_paper.tex`
> Fixed on the gridworld and applied unchanged, ten rollouts per survivor come within 0.009 [0.004, 0.014] of matched selection on screened ALFWorld with 19\% of its rollouts
file: `manuscript/example_paper.tex`
> In WebShop the privileged action is the best candidate in only 29\% and 20\% of trajectories: on the 7B pool the privileged screen (0.044 [0.015, 0.075] at five rollouts) is no better than screening with Qwen3.8-flash's first proposal (0.059), and on the Llama pool it loses 0.26 [0.20, 0.32], more than greedy replay (0.13).
limits: the screen "was motivated by an ALFWorld observation", so unscreened pools are the test; cost counts deployed-agent rollouts only, not LLM or planner calls.

### 7. finding: An LLM that reads the failed log, names a step and proposes two fixes, verified by 3 deployed-agent replays, gains 0.32 vs 0.22 unverified; the candidate set, not verification, is the bottleneck (best proposal in hindsight worth only 0.37).
file: `manuscript/example_paper.tex`
> Scored on ten fresh rollouts per branch, the pipeline gains 0.32 [0.22, 0.40] with six rollouts per trajectory, against 0.22 [0.14, 0.30] for applying the first proposal unverified. Matched selection over the LLM-proposed candidates at three fixed positions, a different candidate set, gains 0.64 with 83 rollouts. The pipeline's gap lies mostly in its candidates: the better of its two proposals in hindsight is worth only 0.37
limits: exploratory follow-up specified before running; 60 unscreened failed 7B logs; Qwen3.8-flash with reasoning as proposer; the 0.63 vs 0.16 split by planner-action is post hoc.

### 8. technique: Cross-fitted selector evaluation: deployed rollouts are randomly split into two halves per split; a selector sees only the selection fold (capped at the budget) and is scored on the other fold, with matched selection as the reference and a positive control vs random.
file: `framework/repair_eval/evaluate.py`
>             for fold, (aa, bb) in enumerate(((slice(0, h), slice(h, n)), (slice(h, n), slice(0, h)))):
>                 sel = full(a, z[:, aa][:, :budget].mean(axis=1))
>                 ev = gains(a, full(a, z[:, bb].mean(axis=1)), objective)
>                 matched.append(float(best_weights(gains(a, sel, objective)) @ ev))
file: `framework/repair_eval/evaluate.py`
>                     # Only the selection outcomes reach the plugin. No held-out values or metadata.
file: `framework/repair_eval/evaluate.py`
>     result["positive_control"]["pass"] = result["positive_control"]["ci"][0] > 0.10
