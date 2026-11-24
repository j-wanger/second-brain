---
repo: PointFiveLabs__ai-efficiency-benchmark
url: https://github.com/PointFiveLabs/ai-efficiency-benchmark
commit: b2d9eae84a6b9bed78d483589a9e587b442a2ec9
studied: 2026-11-16
files_read: [README.md, runner.py, docs/ARM_PROVENANCE.md, docs/BENCHMARK_CAMPAIGN_PROTOCOL.md, docs/BENCHMARK_MAP.md, docs/PRE_REGISTRATION.md, docs/PRE_REGISTRATION_EXPANSION.md, docs/RUN_PROVENANCE.md, deliverables/RTK_V076_ANALYSIS.md, deliverables/TASK_DIFFICULTY_ANALYSIS.md, deliverables/TOKEN_ACCOUNTING_REPORT.md, deliverables/TOOL_TOKEN_ANALYSIS.md, deliverables/SUMMARY_MACHINE_READABLE.json, deliverables/stats_holdout.json, component/README.md, component/contextbench/PRESERVATION_EVAL_CONTRACT.md, component/structural_retrieval/go_structural_bench.md, component/structural_retrieval/retrieval_quality_matrix.md, component/locoeval/summary.json]
---
A pre-registered, paired benchmark that runs Claude Code headless with and without context-"efficiency" layers (output compressors, retrieval rankers, an API-boundary proxy) and measures provider-billed cost per successful task under deterministic judges.

## Items

### 1. idea: Judge context-optimization layers by billed cost per successful execution, not tokens removed; cache pricing, extra agent turns and cheap failures make token counts mislead.
file: `README.md`
> - **Cache pricing.** Most agent spend is prompt-cache traffic, billed at
>   0.1×–1.25× the input price. A removed token rarely saves a full token's
>   price.
> - **Agent behavior.** An agent that receives less context may search
>   again, retry, or add turns — and every added turn re-transmits the
>   whole context prefix.
> - **Success.** A run that fails early is cheap. Cheap failures are not
>   savings.

### 2. finding: A 9-gate compressor cut haiku tool tokens 54% (29,057→13,359) and was cheapest there, but on sonnet/opus it was "cost transfer": +22–52k cache_read from extra exploration; headroom proxy inflated cache_read +43–78% and cost +60% on negative controls.
file: `deliverables/TOKEN_ACCOUNTING_REPORT.md`
> | haiku/9gate | 27 | 13,326 | 157,482 | 1,236 | **29,057→13,359 (−54%)** |
file: `deliverables/TOKEN_ACCOUNTING_REPORT.md`
> 1. **Where the money goes**: cache_read dominates total token flow on every
>    arm (100–200k/run vs ~1–3k uncached input). Any layer that inflates context
>    (headroom: +43–78% cache_read; 9gate on strong models: +14–44%) pays for it
>    on every subsequent turn.
> 2. **Genuine efficiency vs cost transfer** (§16): haiku/9gate is genuine —
>    54% tool-token reduction, highest success, lowest cost, despite +0.6 turns.
>    sonnet+opus/9gate is **cost transfer** — negligible compressible payload
>    (1.6–2.6k tool tokens raw), yet +22–52k cache_read and +150–240 output
>    tokens from extra exploration turns → higher total cost at equal-or-lower
>    success. headroom is **negative transfer everywhere measured**: no success
>    gain, largest context, largest cost (incl. +60% on negative controls where
>    there is nothing to optimize).
file: `deliverables/SUMMARY_MACHINE_READABLE.json`
>  "holdout_not_reproduced": [
>   "9gate_haiku_cost_win_on_light_mix"
>  ],
limits: characterization split means per run; Claude Code 2.1.201, claude-haiku-4-5 / claude-sonnet-5 / claude-opus-4-8; whole campaign 1120 runs, 45 tasks; the 9gate haiku cost win did not reproduce on holdout; tool-output token counts are local-BPE estimates and thinking tokens are unavailable; n(tasks/family) is small (1–3).

### 3. finding: Lossy output compression without query awareness broke a pipe (`git ls-files | wc -l` gave 126 instead of 759, 100% reproducible) and raised repeated searches to 36% vs 31% baseline as the agent re-grepped.
file: `deliverables/RTK_V076_ANALYSIS.md`
> - **Production defect found (headline)**: deterministic pipe corruption —
>   `git ls-files | wc -l` → 126 (compressed line count) instead of 759, 100%
>   reproducible across models/efforts (shell_workflow 0/12 in characterization
file: `deliverables/TOOL_TOKEN_ANALYSIS.md`
> | baseline | 1,171 | 40% | 887 | 272 (31%) | 1.33 MB | 461 |
> | v0.7.6 | 1,149 | 47% | 882 | 314 (36%) | 1.23 MB | 396 |
file: `deliverables/RTK_V076_ANALYSIS.md`
> - Its higher repeated-search rate (36%) on count tasks it failed shows the
>   cost of lossy compression without query awareness: information dropped →
>   agent re-greps → savings partially refunded.
limits: 4,827 characterization tool calls; repeat-rate attribution is from transcripts of failed count tasks; none further stated.

### 4. finding: On structural retrieval fixtures, ast-grep reached recall 1.00 and 81.7% token savings vs rg's 0.50 and 37.6%; BGE embedding rerank rescued rg's recall but added nothing over ast-grep.
file: `component/structural_retrieval/retrieval_quality_matrix.md`
> | **rg** | 0.50 | 0.17 | 0.50 | 37.6 | 0% | rg |
> | **ast_grep** | **1.00** | **0.67** | **1.00** | **81.7** | 0% | ast_grep |
file: `component/structural_retrieval/retrieval_quality_matrix.md`
> - **BGE rerank *rescues* rg** (recall 0.50→1.00) but can't fix rg's precision (still 0.33) — rg+bge and bge_only sit mid-table.
> - **ast_grep+bge is byte-for-byte identical to ast_grep** (recall 1.0, prec 0.67, savings 81.7). BGE has nothing to improve once candidates are already structural — it only adds an embed round-trip of latency.
file: `component/structural_retrieval/retrieval_quality_matrix.md`
> _2026-05-31. Retrieval quality ONLY — no task success, no agent loop, no API key, no SWE execution. BGE = local `BAAI/bge-small-en-v1.5` sidecar (fastembed, brought up offline on :8765 for this run)._
limits: retrieval quality only, no task success or agent loop; offline Python/Go/TS fixtures, top-K=3; no literal queries in the fixtures to exercise the rg lane.

### 5. technique: Each benchmark run gets a fresh workdir and fake $HOME, an env scrubbed of CLAUDE/ANTHROPIC/RTK vars, project-only settings, a per-block seeded arm order, and a cumulative spend cap checked before each run.
file: `runner.py`
> def clean_env(api_key: str) -> dict:
>     env = {k: v for k, v in os.environ.items()
>            if not re.match(r"^(CLAUDE|ANTHROPIC|RTK)", k)}
file: `runner.py`
>     order = list(ARMS)
>     random.Random(SEED + block["block_idx"]).shuffle(order)
file: `runner.py`
>             if SPENT >= block["cap"]:
>                 rows.append({"block_id": block["block_id"], "arm": arm,
>                              "status": "not_run", "failure_reason": "budget_cap"})
file: `docs/RUN_PROVENANCE.md`
> ^(CLAUDE|ANTHROPIC|RTK); per-arm settings via --setting-sources project
> (user settings, which carry production RTK hooks, never load); workdirs
> outside any repo (no CLAUDE.md walk-up); shared services (embedding sidecar,

### 6. technique: A deterministic judge fails a run on forbidden or out-of-scope file edits, a failing test command, or missing answer regexes, and checks counts against a value recomputed from the fresh workdir.
file: `runner.py`
>         if bad:
>             return False, "forbidden_file_changed"
>         if allowed and c not in allowed and forb != ["*"]:
>             return False, "out_of_scope_edit"
file: `runner.py`
>     if j.get("dynamic_count") and dyn_expected is not None:
>         if not re.search(rf"\b{dyn_expected}\b", result_text or ""):
>             return False, f"dynamic_count_missing:{dyn_expected}"

### 7. instance: Cheap component screens for evidence preservation (traceback and marker recall) run before paid end-to-end runs; they are treated as necessary but not sufficient, and caught the pipe-corruption class first. (unmeasured)
file: `component/README.md`
> Component metrics are necessary screens, not sufficient evidence: a layer
> must pass them, but passing them says nothing about the provider bill.
file: `component/README.md`
> - the shell-pipeline corruption class (ranked output fed into a program
>   that expected raw bytes) surfaced in the InterCode proxy;

### 8. instance: The evaluation is pre-registered: tasks, arms, judges, metrics and decision rules are frozen before spend, holdout is unread until characterization conclusions are frozen, and no system tuning is allowed during the campaign. (unmeasured)
file: `docs/PRE_REGISTRATION.md`
> Frozen BEFORE any characterization/holdout spend. Amendments after the first
> characterization run are prohibited except documented fixture/infrastructure
> defects (logged in FAILURE_AUDIT.md).
file: `docs/PRE_REGISTRATION.md`
> - No tuning of any system during the campaign; improvement ideas → recorded
>   as hypotheses only.

### 9. finding: In one coding-agent cost benchmark, author-assigned labels tracked results for easy to hard (success 1.00, .955, .841), but very_hard was miscalibrated (.909): 2 of 4 very_hard tasks were long read-only chains
file: `deliverables/TASK_DIFFICULTY_ANALYSIS.md`
> Pre-assigned vs empirical (baseline arm): easy sr 1.00/2.9 turns/$0.036 →
> medium .955/4.3/$0.048 → hard .841/11.5/$0.119 — monotonic, labels valid.
> **very_hard miscalibrated**: sr .909, 8.7 turns, $0.072 (easier than hard).
> Cause: 2 of 4 very_hard tasks (long_click_audit, long_synth_incident) are
> read-only chains that models handle above expectation; dbg_multi_batch and
> log_prod_hard behave as intended. Action: labels kept frozen; flagged for the
> next suite revision (split "long" from "hard").
limits: Baseline arm only, all models pooled (Claude haiku/sonnet runs, 27 characterization tasks, 2 reps); very_hard has only 4 tasks; the cause is the authors' reading, not tested.
decision: evaluation/9 (supports): Shows a length-based label overrating difficulty: long but read-only tasks were easier, which supports not taking size or length alone as the difficulty gauge.
