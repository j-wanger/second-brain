---
repo: alphaXiv__agent-as-a-router-c4474ce1
url: https://github.com/alphaXiv/agent-as-a-router-c4474ce1
commit: 9cf2ded45de6e92014021f37c1e039cd85373181
studied: 2026-11-16
files_read: [README.md, docs/HANDBOOK.md, agentic-artifacts/PAPER.md, agentic-artifacts/README.md, agentic-artifacts/logic/claims.md, agentic-artifacts/logic/experiments.md, agentic-artifacts/logic/solution/architecture.md, agentic-artifacts/logic/solution/constraints.md, agentic-artifacts/src/configs/router_eval.md, agentic-artifacts/trace/exploration_tree.yaml, agentic-artifacts/evidence/tables/ood176_baseline_table.md, agentic-artifacts/evidence/tables/acrouter_release_summary.csv, src/acrouter_repro/constants.py, src/acrouter_repro/ood_repro.py, src/acrouter_repro/id_repro.py, src/acrouter_repro/inference.py, src/acrouter_repro/sandbox_verifier.py, src/routing/AGENT_ROUTER.py, src/routing/prompts.py, demos/commercial_cli_router/router_mvp.py, demos/api_coding_solver/solve.py, outputs/current/summary.md, outputs/acrouter_ood176/ood_metrics.json, outputs/id_val_ablation/id_metrics.json]
---
Offline reproduction bundle for "Agent-as-a-Router" (ACRouter): routing coding tasks across 8 backend LLMs under a quality-cost tradeoff, replayed over cached task x model result matrices (CodeRouterBench). The headline out-of-distribution policy in code is a verify-and-escalate cascade, not an LLM router.

## Items

### 1. finding: On OOD176 (176 tasks x 8 models), the verify-and-escalate router reaches 73.30 AvgPerf and 15.9 cumulative regret at 0.85 Perf/$, vs Always-Opus 63.64 / 43.7 / 0.33 and Oracle 78.98.
file: `agentic-artifacts/evidence/tables/ood176_baseline_table.md`
> | Bound | Oracle | 57.00 | 0.0 | 8.20 | 176 | 78.98 | 0.0 | 2.86 | reward_oracle |
> | Agent-as-a-Router | ACRouter (ours) | 49.98 | 205.5 | 3.79 | 176 | 73.30 | 15.9 | 0.85 | acrouter_unique_release_ood176 |
file: `agentic-artifacts/evidence/tables/ood176_baseline_table.md`
> | Single-Model Baselines | Always-Opus 4.6 | 43.83 | 387.1 | 1.29 | 176 | 63.64 | 43.7 | 0.33 | always:claude-opus-4-6 |
file: `README.md`
> - The public OOD176 matrix is the cleaned release, so absolute scores differ slightly from the paper snapshot while the router ranking holds. The replay verifies routing on cached scores only; it does not re-run any LLM or rebuild the benchmark.
limits: n=176 OOD tasks, single replay over cached scores, no LLM re-run; public matrix is a cleaned release so absolute scores differ from the paper snapshot. Code shows the cascade stops on the cached `resolved` label (hidden-test outcome), so replay assumes a perfect verifier; the sandbox_verifier docstring says the router should use only verifier responses. The table notes that RouteLLM-BERT uses an RouteLLM-SW proxy and that a Qwen3.5-0.8B OOD112 figure differs (25.00 vs 55.36) from the paper's LaTeX table.

### 2. finding: Static trained routers that look competitive in-distribution (ID AvgPerf about 46 to 47) collapse out of distribution: TF-IDF+MLP 13.07, LogReg 28.98, RouteLLM-MF 32.95 OOD AvgPerf, below Random at 40.34; online bandits reach 53.98 to 55.11.
file: `agentic-artifacts/evidence/tables/ood176_baseline_table.md`
> | Dynamic: Online Bandit | LinTS | 46.48 | 307.4 | 4.49 | 176 | 53.98 | 46.4 | 1.05 | online_lints_cost_aware |
> | Dynamic: Online Bandit | LinUCB | 46.84 | 296.9 | 4.38 | 176 | 55.11 | 46.7 | 0.73 | online_linucb_cost_aware |
file: `agentic-artifacts/evidence/tables/ood176_baseline_table.md`
> | Static: Trained Policy | LogReg | 47.26 | 284.4 | 6.27 | 176 | 28.98 | 86.0 | 3.88 | old112_published_replay_plus_new64_router_or_modal:T1_LogReg_metrics.json |
file: `agentic-artifacts/evidence/tables/ood176_baseline_table.md`
> | Static: Trained Policy | TF-IDF+MLP | 46.97 | 292.8 | 6.11 | 176 | 13.07 | 113.7 | 2.60 | old112_published_replay_plus_new64_router_or_modal:T2_TFIDF_MLP_metrics.json |
file: `agentic-artifacts/evidence/tables/ood176_baseline_table.md`
> | Static: Trained Policy | RouteLLM-MF | 46.16 | 316.5 | 6.19 | 176 | 32.95 | 78.7 | 7.93 | old112_published_replay_plus_new64_router_or_modal:T3_RouteLLM_MF_metrics.json |
> | Single-Model Baselines | Always-Opus 4.6 | 43.83 | 387.1 | 1.29 | 176 | 63.64 | 43.7 | 0.33 | always:claude-opus-4-6 |
> | Single-Model Baselines | Always-Kimi-K2.5 | 36.66 | 593.3 | 12.62 | 176 | 19.89 | 101.4 | 13.60 | always:kimi-k2.5 |
> | Single-Model Baselines | Always-Qwen3.5-Plus | 37.16 | 580.2 | 2.05 | 176 | 27.27 | 88.9 | 4.39 | always:qwen3.5-plus |
> | Single-Model Baselines | Random | 38.75 | 533.6 | 2.48 | 176 | 40.34 | 70.9 | 0.73 | random_10_seed_mean |
file: `agentic-artifacts/evidence/tables/ood176_baseline_table.md`
> - LogReg: Old112 published decisions replayed; New64 is predicted by the saved LogReg router on real New64 prompts.
limits: n=176; ID columns copied unchanged from a provided table while OOD columns are recomputed; Random is a mean over seeds 42-51; static routers replay published Old112 decisions plus saved-checkpoint predictions on New64, so the two halves come from different runs.

### 3. technique: Verify-and-escalate cascade: try cheap models in order (MiniMax, Kimi, GPT-5.4, GLM-5), stop at the first verified pass, and escalate to Opus only when at least k=2 cheap attempts produced patches that apply but none resolved.
file: `src/acrouter_repro/constants.py`
> OOD_CHEAP_CHAIN = ["MiniMax-M2.7", "kimi-k2.5", "gpt-5.4", "glm-5"]
> OOD_ESCALATE_TO = "claude-opus-4-6"
file: `src/acrouter_repro/ood_repro.py`
>         escalated = False
>         if final_resolved < 1.0 and cheap_apply_count >= k:
file: `outputs/current/summary.md`
> ID uses the configured clean policy shown in the table. OOD uses the k=2 verify-and-escalate cascade with an explicit sandbox verifier: MiniMax -> Kimi -> GPT-5.4 -> GLM-5, then Opus only when at least two cheap attempts produce apply_ok.

### 4. finding: On OOD176 the cascade escalated 29 times in 176 tasks, averaged 2.66 model attempts per task, and spent 86.72 USD total with 85.8% of final patches applying.
file: `outputs/acrouter_ood176/ood_metrics.json`
>   "$Total": 86.72,
>   "Apply_ok%": 85.8,
>   "AvgPerf%": 73.3,
>   "AvgSteps": 2.66,
>   "CumReg": 15.9,
>   "Escalations": 29,
file: `outputs/acrouter_ood176/ood_metrics.json`
>   "n": 176,
limits: single replay on cached results (n=176); costs are summed over every model tried in the chain, computed from a mirrored pricing table.

### 5. technique: Router quality is scored as cost-aware regret: per-task reward is resolved minus 0.1 x USD cost, regret is the gap to the best model's reward, and Perf/$ and total cost are reported alongside pass rate.
file: `src/acrouter_repro/constants.py`
> REWARD_COST_WEIGHT = 0.1
file: `src/acrouter_repro/ood_repro.py`
>         cum_reg += data.reward_oracle_value[tid] - (perf - REWARD_COST_WEIGHT * cost)
file: `agentic-artifacts/trace/exploration_tree.yaml`
>     summary: "Quality-only model selection hides expensive decisions that matter for cost-aware regret."
>     lesson: "Report AvgPerf, cumulative regret, total cost, and Perf/USD together."

### 6. technique: In-distribution routing uses a hierarchical group-to-model map: pick the best model per task group at the finest level that has at least 50 samples, with scores shrunk toward the global model mean (weight 500), falling back to coarser groups then a global default.
file: `src/acrouter_repro/id_repro.py`
>     modes: tuple[str, ...] = ("first3", "source", "dimension"),
>     min_count: int = 50,
>     shrink: float = 500.0,
file: `src/acrouter_repro/id_repro.py`
>                 value = (sum(values) + shrink * global_mean.get(model, 0.0)) / (
>                     len(values) + shrink
>                 )

### 7. finding: On the 2919-task ID test split the hierarchical policy reaches 50.14 AvgPerf and 202.0 CumReg at 22.31 USD, vs 47.5 AvgPerf and 278.1 CumReg for per-dimension voter selection.
file: `outputs/current/summary.md`
> | ID | 2919 | 50.14 | 202.0 | 22.31 | 2.25 | 0.2395 | missing_score=1, policy=hierarchical, tune=train+val, eval=test, leakage=none |
file: `outputs/id_val_ablation/id_metrics.json`
>   "$Total": 12.9,
>   "AvgPerf%": 47.5,
>   "CumReg": 278.1,
file: `outputs/id_val_ablation/id_metrics.json`
>   "missing_score": 196,
limits: one split, n=2919; the hierarchical run tunes on train+val while the voter run tunes on val only, and the voter run has 196 tasks with missing scores vs 1, so the comparison is not like-for-like; the voter run is cheaper (12.9 vs 22.31 USD).

### 8. technique: A separate LLM router module keeps memory as {dimension: {model: [quality scores]}} updated from zero-cost local feedback tools (syntax check, prompt-visible tests capped at 5) instead of ground truth, with one router call per task.
file: `src/routing/AGENT_ROUTER.py`
> - Tools: check_syntax, run_visible_tests, estimate_quality (all local, <100ms)
> - Memory: {dimension: {model: [quality_scores]}} accumulates over time
> - No extra LLM calls: 1 router call per task, same as v1
file: `src/routing/AGENT_ROUTER.py`
>     total = min(len(examples), 5)  # Cap at 5 to keep fast

### 9. instance: The repo ships an agent-readable research index: a root manifest with a suggested load order so an agent can judge relevance before loading more, claims bound to evidence files, and rejected design paths kept with their lessons (unmeasured).
file: `agentic-artifacts/PAPER.md`
> This root manifest lets an agent decide whether the ACRouter artifact is
> relevant before loading deeper files. It indexes the logic, source
file: `agentic-artifacts/logic/claims.md`
> The claims are intentionally compact so agents can load only the evidence files
> needed for a specific question. Failed or rejected design paths are recorded in
