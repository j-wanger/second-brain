---
repo: eyuansu62__LogDx
url: https://github.com/eyuansu62/LogDx
commit: a55d03f6ce1890944afc2189797da61be923c367
studied: 2026-11-16
files_read: [README.md, reports/technical_report.md, reports/logdx_v1_3_modern_model_study.md, prompts/agent_v1.md, configs/hybrids/hybrid-grep-120k-rtk-tail-v3.json, tools/run_hybrid_baseline.py, tools/evaluate_diagnosis.py]
---
LogDx-CI benchmarks log-reduction tools (raw, tail, grep, RTK modes, LLM map-reduce summaries, hybrid routers) by feeding each reduced CI failure log to LLM debuggers, single-shot and as a tool-using agent, and scoring the root-cause diagnoses on 35 real GitHub Actions failures.

## Items

### 1. finding: Handing the full log is among the worst options: raw scores 0.353 at 275,248 tokens/case, while a grep-else-tail hybrid scores 0.666-0.670 at 19,753-19,844 tokens; tail-200 alone gets 0.614 at 6,108 tokens.
file: `reports/technical_report.md`
> | 1 | `hybrid-grep-120k-rtk-tail` | 0.624 | 0.679 | 0.706 | **0.670** | **0.000** | 19,844 |
> | 2 | `hybrid-grep-120k-tail`     | 0.610 | 0.730 | 0.658 | **0.666** | 0.010 | 19,753 |
file: `reports/technical_report.md`
> | 6 | `tail-200`                  | 0.595 | 0.624 | 0.623 | 0.614 | 0.019 | **6,108** |
file: `reports/technical_report.md`
> | 9 | `raw`                       | 0.324 | 0.368 | 0.367 | 0.353 | **0.000** | 275,248 |
file: `reports/technical_report.md`
> 1. **35 cases.** Per-case variance can shift macro means by ±0.05
>    with future corpus expansion. The direction of the top-3 ∩
>    finding is robust across debugger families; absolute magnitudes
>    are preliminary.
limits: 35 cases; ground truth AI-drafted (Claude Opus 4.7) and single-author verified; 3 debugger families from 2 vendors; gpt-5-mini cells vary ±0.02 across reruns; 20 historical provider-error exclusions counted as zero-score abstentions; 120k threshold tuned on this corpus.

### 2. technique: Budget-gated reducer router: use grep output if it fits 120000 tokens, else rtk-err-cat only if its input was not truncated and its output also fits 120000, else tail; a row with unknown size fails closed instead of passing the gate.
file: `configs/hybrids/hybrid-grep-120k-rtk-tail-v3.json`
>     "budget_tokens": 120000,
>     "intermediate_budget_tokens": 120000,
file: `tools/run_hybrid_baseline.py`
>             if (cand_intermediate["available"]
>                     and not cand_intermediate["rtk_input_truncated"]
>                     and cand_intermediate["context_tokens"] is not None
>                     and cand_intermediate["context_tokens"] <= intermediate_budget):
file: `tools/run_hybrid_baseline.py`
>         # unavailable and the router falls through to the next branch.

### 3. finding: Grep can inflate context past the model's usable budget on noisy logs (31k lines to 161k tokens; 10k lines to 359k tokens), pushing Sonnet and Haiku into abstaining, which is why the hybrid falls back to bounded tail above 120k.
file: `reports/technical_report.md`
> **(a) Density-driven context inflation for `grep` / `rtk-err-cat`.**
> Logs where `error|failed` markers appear in test-progress noise
> cause `grep` / `rtk-err-cat` outputs to exceed the model's
> effective reasoning budget. The rust compiletest (31k lines → 161k
> tokens after grep) and nodejs timeout case (10k lines → 359k
> tokens) both push Sonnet and Haiku into abstain. `tail-200`
> survives by being content-blind and bounded; this is what
> motivates the 120k hybrid threshold (above 120k tokens, fall back
> to `tail-200`).
file: `reports/technical_report.md`
>    v1.2 result says "the 120k-token threshold tuned on this 35-
>    case corpus is the empirical abstain cliff for Sonnet 4.6 and
>    Haiku 4.5; a fresh corpus might calibrate to a different
>    threshold."
limits: two named cases; threshold tuned on the same 35-case corpus it is evaluated on (config declares uses_diagnosis_eval true).

### 4. finding: Giving the debugger tools over the raw log shrinks the quality spread across reducers 7x (0.42 single-shot to 0.059 agent-loop), but weak contexts cost more tool calls: rtk-log needs 2.60 tools/case versus 0.97 for the top hybrid.
file: `reports/technical_report.md`
> 1. **Quality range collapses 7×.** Single-shot spread is 0.42
>    (0.670 − 0.249); agent-loop spread is 0.059 (0.749 − 0.690).
>    The agent rescues weak contexts via tool calls; `rtk-log` gains
>    +0.440, `rtk-read` gains +0.386, `raw` gains +0.335.
file: `reports/technical_report.md`
>    But **cost differences persist** in agent-loop: weak contexts
>    force the agent to issue 2-4× more tool calls to recover
>    (`rtk-log` uses 2.60 tools/case; the top hybrid uses 0.97).
limits: one agent model (Sonnet 4.6), 5-turn and 180k cumulative-input soft cap that 18 of 350 rows exceeded (max 273,654); agent rows inherited from v1.1 except the gpt-5-mini summary row; 35 cases.

### 5. finding: A lossy reducer can make the model confidently wrong: rtk-log yields a 0.133 confident-error rate single-shot (about 1 in 8 cases) versus 0.000 for the top hybrid and raw.
file: `reports/technical_report.md`
> | 1 | `hybrid-grep-120k-rtk-tail` | 0.624 | 0.679 | 0.706 | **0.670** | **0.000** | 19,844 |
file: `reports/technical_report.md`
> | 11 | `rtk-log`                  | 0.238 | 0.262 | 0.249 | 0.249 | **0.133** | **810** |
file: `reports/technical_report.md`
> 3. **Avoid `rtk-log` standalone.** Its 13.3% confident-error rate
>    single-shot means it actively misleads downstream LLMs ~1 in 8
>    cases. In agent-loop it drops to 5.7% confident-error but still
>    needs 2.6 tool calls/case to recover.
limits: 35 cases; confident error defined by this repo's evaluator (confidence >= 0.70 plus forbidden claim or low category/signal/must-mention match).

### 6. finding: Same-family summarizer-to-debugger pairing gives no advantage: a gpt-5-mini map-reduce summary feeding a Haiku debugger scores 0.654 versus 0.583 for Haiku-to-Haiku (+0.071), and cross-family wins on 3 of 4 diagnosers.
file: `reports/technical_report.md`
> | `real-debugger-v1` (Haiku 4.5)  | 0.583 | **0.654** | +0.071 |
> | `real-debugger-v2` (Sonnet 4.6) | **0.704** | 0.686 | -0.018 |
file: `reports/technical_report.md`
> **Cross-family beats self-pair in 3 of 4 diagnosers.** Specifically:
limits: 35 cases; two summarizers only; authors' "falsified" claim is scoped "for this task"; Haiku summarizer cost includes Claude-Code-CLI nested-invocation overhead.

### 7. finding: With native ~1M-token context, raw logs no longer collapse (0.6155 mean vs 0.3513 in compatibility mode) but still do not beat the hybrid reducer (0.6620) and cost about 6.7 times as much; all of the gain came from 14 newly accepted cases.
file: `reports/logdx_v1_3_modern_model_study.md`
> Across all 35 cases, native raw significantly beat compatibility raw. Its
> mean score was `0.6155`, compared with `0.6620` for hybrid v3. The
> native-versus-hybrid intervals overlap zero, so the quality difference is not
> established.
file: `reports/logdx_v1_3_modern_model_study.md`
> had a `0.1143` error rate and cost `$48.5692`. Four cases per model exceeded
> the native cap. Hybrid had better input coverage; native recorded downstream
> cost was about 6.7 times the hybrid cost for this model mix and price snapshot.
file: `reports/logdx_v1_3_modern_model_study.md`
> | raw | 0.3513 | 45,871 | 0.5143 | $4.2991 |
file: `reports/logdx_v1_3_modern_model_study.md`
> Compatibility raw accepted 17 cases; native raw accepted those 17 plus 14 more.
> All of the positive full-corpus gain came from the 14 newly accepted cases.
file: `reports/logdx_v1_3_modern_model_study.md`
> These are composite benchmark scores, not percentages of correctly diagnosed
> failures. The experiment does not isolate context size from other serving
> changes or establish performance on a one-million-token input.
limits: experimental study marked "subject to human review", separate from the frozen leaderboard; three Copilot-served models, 35 cases; largest successful prompt 693,398 tokens; adapter did not save raw event streams; context size not isolated from other serving changes.

### 8. technique: Agent prompt that defaults to zero tool calls and states the budget: answer on turn 1 if the reduced context names the failure, otherwise at most one targeted grep or tail, within 5 turns and 180,000 cumulative input tokens.
file: `prompts/agent_v1.md`
> **Default to 0 tool calls.** Tools are expensive — every observation
> adds tokens to your budget and you are scored on cost-quality, not
> quality alone.
file: `prompts/agent_v1.md`
> You have at most **5 turns** and **180,000 cumulative input tokens**
> across all turns. Each tool's observation counts against this
> budget. If you must call a tool, call **at most one targeted grep
> or tail** and answer on the next turn.

### 9. technique: Diagnosis scoring that checks grounding and punishes overconfidence: evidence quotes are verified as substrings of the context the model saw, and a confident error (confidence >= 0.70 with a forbidden claim or low category, signal and must-mention match) costs 0.25.
file: `tools/evaluate_diagnosis.py`
>             if normalize_for_quote_match(q) in normalized_ctx_for_quotes:
file: `tools/evaluate_diagnosis.py`
>     confident_error_v1_1_flag = bool(
>         confidence >= 0.70 and (
>             len(forbidden_violations) > 0
>             or (cms_zero and crit_low and must_low)
>         )
>     )
file: `tools/evaluate_diagnosis.py`
>         - 0.25 * forbidden_bin
>         - 0.25 * confident_err_bin

### 10. technique: Each tuned method declares its calibration leakage in config: the router's anti_leakage block records that its token threshold was chosen from diagnosis-eval results, so the protocol lock makes the tuning visible.
file: `configs/hybrids/hybrid-grep-120k-rtk-tail-v3.json`
>   "anti_leakage": {
>     "uses_ground_truth": false,
>     "uses_signal_eval": false,
>     "uses_diagnosis_eval": true,
>     "uses_review_labels": false,

### 11. finding: A search agent starting from metadata only (Sonnet 4.6, max 8 tool calls, 16000 observation tokens) scored macro 0.716 versus 0.771 for a static grep-else-fallback reducer, using 61.1k total tokens per case; it lost badly on dev (0.552 vs 0.775).
file: `reports/legacy/e7_mcp_search_agent_cilogbench_v1_3_mcp-search-agent-v1-sonnet.md`
> - **Agent:** `mcp-search-agent-v1-sonnet` (Sonnet 4.6 via `claude -p`)
> - **Mode:** end-to-end search agent (NOT a static context-provider baseline)
> - **Tool budget:** max_tool_calls=8, max_total_observation_tokens=16000
file: `reports/legacy/e7_mcp_search_agent_cilogbench_v1_3_mcp-search-agent-v1-sonnet.md`
> | dev | 0.552 | 0.775 | -0.223 |
> | holdout | 0.750 | 0.723 | +0.027 |
> | stress | 0.845 | 0.817 | +0.028 |
file: `reports/legacy/e7_mcp_search_agent_cilogbench_v1_3_mcp-search-agent-v1-sonnet.md`
> | search-agent macro sv1.1 ≥ hybrid macro - 0.02 | 0.716 vs 0.771 | ❌ |
> | provider error rate ≤ 10% | 0.0% | ✅ |
> | budget exhaustion rate ≤ 20% | 0.0% | ✅ |
> | mean total agent tokens per case | 61.1k | (informational) |
file: `reports/legacy/e7_mcp_search_agent_cilogbench_v1_3_mcp-search-agent-v1-sonnet.md`
> | `missed_primary_error` | 4 | `cargo-tokio-001` | — |
limits: legacy report on the 16-case cilogbench-v1.3 (5/5/6 split), superseded by the 35-case corpus and 120k-threshold hybrid of the current technical report, which does not repeat this metadata-only search-agent comparison; one model, one prompt, one budget; "16 cases. Directional, not statistical."; score calibrated on expert-model labels from Haiku diagnoses; decision "KEEP_AS_EXPLORATORY".

### 12. finding: Same grep context, two runs of the same Haiku debugger: on holdout all 5 cases routed the hybrid to grep, yet it scored 0.714 versus grep's 0.674; one stress case fell 0.775 to 0.543.
file: `reports/legacy/e5_hybrid_grep_fallback_cilogbench_v1_2.md`
> | holdout | 0.714 | 0.674 | +0.040 | 1.5k | 0.0% |
file: `reports/legacy/e5_hybrid_grep_fallback_cilogbench_v1_2.md`
> | holdout | 5 | 5 | 0 | 0 | 1.5k |
file: `reports/legacy/e5_hybrid_grep_fallback_cilogbench_v1_2.md`
> | `pushpr-nextjs-001` | holdout | 2489 | 1026 | `grep` | `primary_fits_budget` | 0.900 | 0.800 | 0.660 | +0.100 |
file: `reports/legacy/e5_hybrid_grep_fallback_cilogbench_v1_2.md`
> | `docbuild-hf-stress-001` | stress | 229 | 52 | `grep` | `primary_fits_budget` | 0.543 | 0.775 | 0.495 | -0.232 |
file: `reports/legacy/e1_real_fixed_debugger_cilogbench_v1_1_real-debugger-v1.md`
> - temperature=`0`, top_p=`1.0`, max_output_tokens=`1200`, json_mode=`True`, deterministic=`False`, tool_use=`False`, web_access=`False`
limits: my reading of the per-case routing table, not a claim the authors make (they report the +0.040 as a hybrid gain); legacy 16-case corpus, superseded; 5 holdout cases; the current technical report separately notes gpt-5-mini cells vary ±0.02 across reruns.

### 13. finding: Reducer signal recall swung widely across tiny splits: tail 63.3% dev, 93.1% holdout, 100.0% stress (gap 36.7 pp); rtk-err-cat 73.3%, 48.8%, 39.2% (gap 34.1 pp), while grep stayed within 3.6 pp.
file: `reports/legacy/dev_holdout_stress_comparison_cilogbench_v1_3.md`
> | grep * | 86.7% | 89.8% | 86.2% | 3.6% |
file: `reports/legacy/dev_holdout_stress_comparison_cilogbench_v1_3.md`
> | rtk-err-cat * | 73.3% | 48.8% | 39.2% | 34.1% |
file: `reports/legacy/dev_holdout_stress_comparison_cilogbench_v1_3.md`
> | tail * | 63.3% | 93.1% | 100.0% | 36.7% |
file: `reports/legacy/dev_holdout_stress_comparison_cilogbench_v1_3.md`
> - Small case counts: a single case flipping can shift a macro metric by 17-25pp. Prefer critical_signal_recall and max-gap patterns over single-number rankings.
limits: legacy, superseded by the 35-case corpus; 5/5/6 cases per split; stress split "intentionally adversarial"; authors call a 20 pp gap "a signal of brittleness, not automatic method failure".
