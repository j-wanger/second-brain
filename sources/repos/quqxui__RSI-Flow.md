---
repo: quqxui__RSI-Flow
url: https://github.com/quqxui/RSI-Flow
commit: 0f87c2b198f22e5697853cfc6d0bf2d002e48ca7
studied: 2026-11-16
files_read: [README.md, examples/deepseek_proposer/prompt.md, examples/deepseek_proposer/runner.py, examples/config.json, src/rsi/stage_3_diagnosis/stage.py, src/rsi/stage_4_improvement/stage.py, src/rsi/stage_5_validation/stage.py, src/rsi/stage_6_selection/stage.py, src/rsi/support_7/comparison.py, src/rsi/support_7/adapters.py, src/rsi/stage_1_definition/stage.py, integrations/terminal_bench/candidate_round_five.py, integrations/terminal_bench/audit_forward.py]
---
A recursive self-improvement workflow that edits an agent's prompts or harness files from imported task experience, compares baseline and candidate under a fixed task protocol, and deploys or rolls back the change. Proposal, execution and evaluation are separate pluggable components.

## Items

### 1. technique: A candidate agent edit is accepted only if net acceptance-task gains meet min_improvement, new regressions stay within max_new_regressions, and (optionally) tokens stay under a ratio of baseline; any missing outcome makes it inconclusive.
file: `src/rsi/stage_6_selection/stage.py`
>     if (
>         len(baseline) != len(comparison["expected_task_ids"])
>         or len(candidate) != len(baseline)
>         or any(rate is None for rate in before_rates + after_rates)
>     ):
>         return {"outcome": "inconclusive", "reason": "missing_or_incomparable_outcome"}
file: `src/rsi/stage_6_selection/stage.py`
>         if after_tokens > before_tokens * token_limit:
>             return {
>                 **metrics,
>                 "outcome": "rejected",
>                 "reason": "candidate_token_ratio_exceeded",
>             }
>     accepted = (
>         improvements >= protocol["min_improvement"]
>         and len(regressions) <= protocol["max_new_regressions"]
>     )
file: `examples/config.json`
>     "min_improvement": 1,
>     "max_new_regressions": 0,

### 2. technique: The self-improvement proposer may only change whitelisted fields, and every evidence ID it cites must come from this round's imported experience; anything else is rejected before a candidate is built.
file: `src/rsi/support_7/adapters.py`
>         forbidden = set(changes) - set(allowed_keys)
>         if forbidden:
>             raise RsiError(f"修改超出 allowed_keys：{', '.join(sorted(forbidden))}")
file: `src/rsi/stage_4_improvement/stage.py`
>         available = set(diagnosis.get("experience_ids", []))
>         if not set(evidence_ids).issubset(available):
>             raise RsiError("proposal.evidence_ids 必须来自本轮经验")

### 3. technique: The LLM proposer prompt forbids tool use, task answers and memorizing task IDs, limits the edit to one field, and requires an explicit no_change action when evidence does not justify a change.
file: `examples/deepseek_proposer/prompt.md`
> The only permitted change is the single target field `instructions`, whose value
> must be a complete replacement text string. Do not propose any other field.
file: `examples/deepseek_proposer/prompt.md`
> Generate general project instructions. Do not write task answers or code
> implementations, and do not memorize task IDs. Preserve effective requirements
> from the parent instructions. If all discovered tasks pass and there is no clear
> improvement evidence, return no_change.

### 4. technique: Deployment of an improved agent artifact checks the target's content hash before overwriting, requires the execution backend to confirm it loaded that exact version, and on failure rolls back only to a known version, leaving unknown edits for a human.
file: `src/rsi/stage_6_selection/stage.py`
>     receipt = executor.verify_loaded(path, version)
>     validate_load(receipt)
>     if receipt.get("status") != "verified" or receipt.get("loaded_version") != version:
>         raise RsiError("对象已写入，但执行后端未确认加载指定版本")
file: `src/rsi/stage_6_selection/stage.py`
>         # Compensate only a known version; preserve concurrent/manual edits.
>         try:
>             actual = digest(path.read_bytes())
>             pending["actual_version"] = actual
>             if actual == version:
>                 target.apply(store.artifact(expected).read_bytes(), path)
>             elif actual != expected:
>                 raise RsiError("对象当前内容未知，保留冲突供人工处理")

### 5. technique: Failure diagnosis counts recurrence by distinct task, not by run, keeps outcomes split per loaded version, and states that repeated observations do not establish a shared cause; private validation trials are excluded from the evidence.
file: `src/rsi/stage_3_diagnosis/stage.py`
>         "recurrence_unit": "distinct (source, task_id); repeated runs are evidence events",
>         "observation_unit": "imported event, grouped by (source, task_id, loaded_version)",
>         "evidence_scope": "persistent imported experience only; private validation trials excluded",
>         "interpretation": "Repeated observations do not establish a shared cause or stable defect; input, model and protocol still require matched checks.",

### 6. idea: Self-improvement of agents should separate task execution, proposal generation and evaluation, compare original and candidate under a fixed protocol, and keep rollback available.
file: `README.md`
> It uses task experience to build and evaluate changes to prompts, workflows,
> and other editable artifacts. It compares the original and candidate under a
> fixed evaluation protocol, applies accepted changes, and supports rollback.
> 
> Task execution, proposal generation, and evaluation use separate components.
