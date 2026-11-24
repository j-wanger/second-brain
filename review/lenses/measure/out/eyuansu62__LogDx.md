---
repo: eyuansu62__LogDx
lens: measure
docs_read: [reports/legacy/cilogbench_v1_3_freeze_memo.md, reports/legacy/cilogbench-v1.3_real_debugger_real-debugger-v2.md, reports/legacy/dev_diagnosis_eval_debugger-v1-mock.md, reports/legacy/dev_diagnosis_eval_real-debugger-v1.md, reports/legacy/dev_diagnosis_eval_real-debugger-v2.md, reports/legacy/dev_diagnosis_eval_stub-debugger-v1.md, reports/legacy/dev_holdout_stress_comparison_cilogbench_v1_1.md, reports/legacy/dev_holdout_stress_comparison_cilogbench_v1_3.md, reports/legacy/dev_vs_holdout_cilogbench_v1.md, reports/legacy/e1_real_fixed_debugger_cilogbench_v1_1_real-debugger-v1.md, reports/legacy/e3_real_llm_summary_cilogbench_v1_2_haiku.md, reports/legacy/e5_hybrid_grep_fallback_cilogbench_v1_2.md, reports/legacy/e6_second_debugger_cilogbench_v1_3_real-debugger-v2.md, reports/legacy/e7_mcp_search_agent_cilogbench_v1_3_mcp-search-agent-v1-sonnet.md, reports/legacy/holdout_diagnosis_eval_debugger-v1-mock.md, reports/legacy/holdout_diagnosis_eval_real-debugger-v2.md, reports/legacy/stress_diagnosis_eval_debugger-v1-mock.md, reports/legacy/stress_diagnosis_eval_real-debugger-v1.md, reports/legacy/stress_diagnosis_eval_real-debugger-v2.md, reports/legacy/stress_diagnosis_eval_stub-debugger-v1.md]
---
## Items

### finding: A search agent starting from metadata only (Sonnet 4.6, max 8 tool calls, 16000 observation tokens) scored macro 0.716 versus 0.771 for a static grep-else-fallback reducer, using 61.1k total tokens per case; it lost badly on dev (0.552 vs 0.775).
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

### finding: Same grep context, two runs of the same Haiku debugger: on holdout all 5 cases routed the hybrid to grep, yet it scored 0.714 versus grep's 0.674; one stress case fell 0.775 to 0.543.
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

### finding: Reducer signal recall swung widely across tiny splits: tail 63.3% dev, 93.1% holdout, 100.0% stress (gap 36.7 pp); rtk-err-cat 73.3%, 48.8%, 39.2% (gap 34.1 pp), while grep stayed within 3.6 pp.
file: `reports/legacy/dev_holdout_stress_comparison_cilogbench_v1_3.md`
> | grep * | 86.7% | 89.8% | 86.2% | 3.6% |
file: `reports/legacy/dev_holdout_stress_comparison_cilogbench_v1_3.md`
> | rtk-err-cat * | 73.3% | 48.8% | 39.2% | 34.1% |
file: `reports/legacy/dev_holdout_stress_comparison_cilogbench_v1_3.md`
> | tail * | 63.3% | 93.1% | 100.0% | 36.7% |
file: `reports/legacy/dev_holdout_stress_comparison_cilogbench_v1_3.md`
> - Small case counts: a single case flipping can shift a macro metric by 17-25pp. Prefer critical_signal_recall and max-gap patterns over single-number rankings.
limits: legacy, superseded by the 35-case corpus; 5/5/6 cases per split; stress split "intentionally adversarial"; authors call a 20 pp gap "a signal of brittleness, not automatic method failure".
