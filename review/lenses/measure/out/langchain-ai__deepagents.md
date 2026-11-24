---
repo: langchain-ai__deepagents
lens: measure
docs_read: [libs/evals/UNIFIED_EVALS.md, libs/evals/UNIFIED_SCORECARD.md]
---
## Items

### finding: Frozen lite eval profile vs full profile on the bare Deep Agents harness: GPT-5.6 terra micro avg@k 0.398 lite vs 0.359 full, luna 0.370 vs 0.326; lite reads higher but keeps terra above luna
file: `libs/evals/UNIFIED_SCORECARD.md`
> ## GPT-5.6 terra
> 
> ### Full (default)
file: `libs/evals/UNIFIED_SCORECARD.md`
> | **micro** | **0.458** | **0.359** |  |
file: `libs/evals/UNIFIED_SCORECARD.md`
> | **micro** | **0.500** | **0.398** |  |
file: `libs/evals/UNIFIED_SCORECARD.md`
> | **micro** | **0.373** | **0.326** |  |
file: `libs/evals/UNIFIED_SCORECARD.md`
> | **micro** | **0.556** | **0.370** |  |
file: `libs/evals/UNIFIED_SCORECARD.md`
> The frozen lite profile uses 15 autonomous, 11 conversation, and 10 context tasks, with three rollouts per task.
limits: only two models have both profiles; 3 rollouts per task; full runs are from different dates and Harbor commits than the lite run; full autonomous for terra scored 14 of 246 errored trials as failures; full context was re-graded on a recalibrated 30-task set with a model judge; the source does not itself state a lite-vs-full fidelity claim.

### finding: A frozen 10-task Context-Bench lite slice, chosen from a six-model three-rollout run on the 30-task set, preserved that run's model order (Sol > Luna > Sonnet > Terra > Opus > GLM)
file: `libs/evals/UNIFIED_EVALS.md`
> **Lite Context slice.** `profile=lite` uses a frozen 10-task subset: `cb-cloud-48`, `cb-cloud-1`, `cb-cloud-21`, `cb-cloud-49`, `cb-cloud-65`, `cb-cloud-69`, `cb-cloud-57`, `cb-cloud-9`, `cb-cloud-7`, and `cb-cloud-4`. It retains every query type and adds a second hard `multi_entity_comparison` and `multi_hop_chain`; its source mix is **1 easy · 3 medium · 6 hard**. The slice was selected from the completed [six-model, three-rollout full-30 run](https://github.com/langchain-ai/deepagents/actions/runs/29883830538): it preserves that run's observed ContextBench order (Sol > Luna > Sonnet > Terra > Opus > GLM), while excluding the sole task with an errored trial. This preserves the measured full-corpus profile for inexpensive monitoring; it does not target an external leaderboard order.
limits: order preservation is in-sample (the slice was selected on the same run it is checked against); six models, three rollouts; the later lite scorecard run shows ties (luna and Opus both 0.900, terra and Sonnet 5 both 0.867 context avg@k), so the order is not strict there; authors say it does not target an external leaderboard order.
