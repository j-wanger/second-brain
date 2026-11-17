---
repo: lanshi17__APC
url: https://github.com/lanshi17/APC
commit: d9d68e4013ff9e56bd2b7da92a575dc0eecef8a1
studied: 2026-11-16
files_read: [README.md, REPRODUCE.md, experiments/apcbench/README.md, apc-pipeline/apc/compiler/rules.py, scripts/auto_apc_gate.py, experiments/apcbench/real_financial.json, experiments/apcbench/real_hle.json, experiments/apcbench/real_judge_agreement_financial.json, experiments/apcbench/real_robust_financial.json, experiments/apcbench/real_gepa.json]
---
APC (Adaptive Prompt Compiler) represents a prompt as a model-agnostic "genome" compiled per model profile (from 15 capability probes), then searched with an evolutionary optimizer and compared against zero-shot, manual, GEPA and ESPO baselines on simulated and real LLM tasks. The paper the README cites (docs/paper-apc.md) is not in the repo; results live in experiments/apcbench/*.json.

## Items

### 1. technique: Prompt compiler applies threshold rules from a probed model profile: few-shot benefit > 0.25 enables at least 2 examples, < 0.08 disables them; JSON reliability < 0.90 forces schema and forbids extra fields
file: `apc-pipeline/apc/compiler/rules.py`
>         v = profile.capability.few_shot_benefit
>         if v > 0.25:
>             genome.examples.enabled = True
>             if genome.examples.count < 2: genome.examples.count = 2
>         elif v < 0.08:
>             genome.examples.enabled = False
>             genome.examples.count = 0
file: `apc-pipeline/apc/compiler/rules.py`
>         v = profile.capability.json_reliability
>         if v < 0.90:
>             genome.output.strictness = "high"
>             genome.output.include_schema_in_prompt = True
>             genome.output.forbid_extra_fields = True

### 2. finding: On a real model (qwen3.8-flash, financial task), the rule-compiled starting prompt (apc-full) scored 0.1521 and 0.1214 at baseline vs 0.6655 zero-shot; after 8-rollout search its holdout was 0.5705 and 0.1334, vs 0.6692 zero-shot
file: `experiments/apcbench/real_financial.json`
>    "method": "apc-full",
>    "model_id": "qwen",
>    "model_version": "qwen3.8-flash",
>    "task": "financial",
>    "seed": 43,
>    "baseline_score": 0.1521,
>    "validation_score": 0.5705,
>    "holdout_score": 0.5705,
>    "budget_used": 8,
file: `experiments/apcbench/real_financial.json`
>    "seed": 44,
>    "baseline_score": 0.1214,
>    "validation_score": 0.1452,
>    "holdout_score": 0.1334,
file: `experiments/apcbench/real_financial.json`
>    "method": "zero-shot",
>    "model_id": "qwen",
>    "model_version": "qwen3.8-flash",
>    "task": "financial",
>    "seed": 45,
>    "baseline_score": 0.6655,
>    "validation_score": 0.6682,
>    "holdout_score": 0.6692,
file: `experiments/apcbench/real_financial.json`
>   "dev_r": 3,
>   "val_n": 6,
>   "hold_n": 15,
limits: one model, one task, holdout n=15, validation n=6, one seed per row; zero-shot measured on a different seed (45) than the apc-full rows; the authors' cited paper analysis is not in the repo.

### 3. finding: On HLE exact-match (n=30 pre-registered, then n=100 confirmatory), optimized prompts did not beat zero-shot: z0 0.392 / 0.4209 vs GEPA 0.412 / 0.4288, with GEPA's prompt 8103 chars vs 906 and 62 rollouts
file: `experiments/apcbench/real_hle.json`
>    "method": "z0",
>    "holdout_score": 0.392,
>    "n_acc": 3,
>    "n_format": 25,
>    "n": 30,
>    "rollouts_used": 0,
>    "elapsed_s": 6726.3,
>    "prompt_chars": 906,
file: `experiments/apcbench/real_hle.json`
>    "method": "gepa",
>    "holdout_score": 0.412,
>    "n_acc": 3,
>    "n_format": 27,
>    "n": 30,
>    "rollouts_used": 62,
>    "elapsed_s": 26463.3,
>    "prompt_chars": 8103,
file: `experiments/apcbench/real_hle.json`
>    "method": "z0",
>    "holdout_score": 0.4209,
>    "n_acc": 14,
>    "n_format": 87,
>    "n": 100,
file: `experiments/apcbench/real_hle.json`
>    "method": "gepa",
>    "holdout_score": 0.4288,
>    "n_acc": 17,
>    "n_format": 85,
>    "n": 100,
file: `experiments/apcbench/real_hle.json`
>   "confirmatory n=100 extension (seed 923, reuse champs) merged 6 rows; pre-registered primary verdict remains the n=30 seed-921 batch"
limits: single seed per batch (921, 923); judge exact-match-normalized-v3.2; model not named in this file; pre-registered primary verdict is the n=30 batch; no significance test in the file.

### 4. finding: An LLM self-judge was far more lenient than the rule scorer on the same 20 outputs (mean 0.8295 vs 0.2061) and only moderately rank-correlated (Spearman 0.5629253270104634)
file: `experiments/apcbench/real_judge_agreement_financial.json`
>  "n": 20,
>  "independence": "self-judge(非独立,弱效度对照)",
file: `experiments/apcbench/real_judge_agreement_financial.json`
>   "spearman": 0.5629253270104634,
>   "mean_rule": 0.2061,
>   "mean_llm": 0.8295
limits: n=20, one task (financial), one model (qwen), one genome; judge is the same model (marked non-independent, weak-validity control).

### 5. finding: temperature-0 reasoning APIs drift about ±.007 within a day and about .028 across days, so prompt-arm comparisons must be paired same-day
file: `REPRODUCE.md`
> - **Pair same-day.** temp=0 reasoning APIs drift ±.007 within a day and ~.028 across
>   days; every verdict in §3.4 uses paired same-day bands (F7 protocol).
limits: none stated (models, sample size and number of repeats not given in this passage).

### 6. technique: Deployment gate picks the prompt arm with best validation score, but among arms within the ±.007 noise band of the best it picks the simplest (zero-shot before manual before searched), at zero extra rollouts
file: `scripts/auto_apc_gate.py`
> def pick(group: list[dict]) -> dict:
>     """argmax val；±.007 噪声带内并列时取组内声明序最前者。"""
>     best = max(g["validation_score"] for g in group)
>     tol = [g for g in group if g["validation_score"] >= best - 0.007]
>     return tol[0]  # 组列表按简洁优先排好

### 7. instance: The repo states that its simulation benchmark results come from a deterministic mock model whose ground-truth gene effects are documented, so they measure optimizer efficiency, not task accuracy (unmeasured)
file: `experiments/apcbench/README.md`
> > 诚实声明：因无真实 LLM API 凭证（`.env` 为空），以下全部结果来自仓库自带的
> > `MockClient` 确定性仿真器。仿真器的 ground-truth 基因效应如下表所示——
