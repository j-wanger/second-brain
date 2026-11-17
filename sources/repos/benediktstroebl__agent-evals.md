---
repo: benediktstroebl__agent-evals
url: https://github.com/benediktstroebl/agent-evals
commit: 5ce7c0c5f988d5c8b5453bf26d3d8831232ca037
studied: 2026-11-16
files_read: [README.md, pareto_frontier_example.ipynb, plot_data_0409.csv, plot_data_0613.csv, LLMDebugger/programming/simple_boosting.py, LLMDebugger/programming/simple_repeat.py, LLMDebugger/programming/simple_incr_temp.py, LLMDebugger/programming/run_simple_repeat.sh, LLMDebugger/programming/run_simple_incr_temp.sh, LLMDebugger/programming/run_simple_boosting.sh, LLMDebugger/programming/logging_utils.py, webarena/scripts/calc_total_cost.py]
---
Code and logs for the paper "AI Agents That Matter" (Kapoor et al., TMLR 2025): re-runs of published agents (Reflexion, LDB, LATS, STeP, WebArena baselines) next to simple baselines, logging cost and time so agents can be compared on cost as well as accuracy.

## Items

### 1. idea: Judge agent designs on a joint cost-accuracy Pareto frontier (non-dominated agents, convex hull) rather than on accuracy alone.
file: `README.md`
> We define the Pareto frontier as the set of points (agents) that are non-dominated by any other agent in terms of mean cost and accuracy. The frontier is constrained to be convex, meaning if two agents lie next to each other on the frontier, any linear combination of these agents should also yield a point that lies on the frontier curve.

### 2. technique: Escalation baseline: try a cheap model first and fall back up a fixed model ladder (llama3-8b first, gpt-4-turbo last) only when the candidate fails the task's visible example tests.
file: `LLMDebugger/programming/simple_boosting.py`
> while step < 4:
>                 if step == 0:
>                     seed_model_name = "llama3-8b"
file: `LLMDebugger/programming/simple_boosting.py`
> is_passing, failed_tests, _ = exe.execute(cur_func_impl, tests_i)
>                 if is_passing:
>                     break
>                 step += 1

### 3. technique: Warming baseline: retry the same model up to 5 times while the answer fails example tests, raising temperature from 0.0 to 0.3 to 0.5 across attempts.
file: `LLMDebugger/programming/simple_incr_temp.py`
> while step < 5:
file: `LLMDebugger/programming/simple_incr_temp.py`
> if step in [0]:
>                     temperature = 0.0
file: `LLMDebugger/programming/simple_incr_temp.py`
> if step in [1, 2]:
>                     temperature = 0.3
file: `LLMDebugger/programming/simple_incr_temp.py`
> if step in [3, 4]:
>                     temperature = 0.5

### 4. finding: On HumanEval (164 tasks, run1), LATS on GPT-4-turbo cost about fifty times the warming baseline yet scored lower; the escalation cascade cost least and scored lowest of the three.
file: `plot_data_0409.csv`
> total_time,total_inference_time,total_prompt_tokens,total_completion_tokens,total_l3_8b_prompt_tokens,total_l3_8b_completion_tokens,total_l3_70b_prompt_tokens,total_l3_70b_completion_tokens,total_gpt_35_prompt_tokens,total_gpt_35_completion_tokens,total_gpt_4_prompt_tokens,total_gpt_4_completion_tokens,total_tasks,total_cost,average_task_time,average_inference_time,average_prompt_tokens,average_completion_tokens,accuracy,min_cost,max_cost,stddev_cost,min_task_time,max_task_time,stddev_task_time,min_inference_time,max_inference_time,stddev_inference_time,median_inference_time,min_prompt_tokens,max_prompt_tokens,stddev_prompt_tokens,min_completion_tokens,max_completion_tokens,stddev_completion_tokens,min_total_tokens,max_total_tokens,stddev_total_tokens,strategy,dataset,model,run
file: `plot_data_0409.csv`
> 47625.77451181412,47548.17015004158,8949357,1225786,0,0,0,0,0,0,8949357,1225786,164,126.26715000000006,290.40106409642755,289.9278667685462,54569.25,7474.304878048781,0.8902439024390244,0.008150000000000001,3.54371,1.195297323370542,6.550110101699829,1494.9131627082825,432.4137752443846,6.548010349273682,1493.4706609249115,431.71973750534573,19.765512704849243,339,250733,86724.80824423002,142,35759,11046.66919034682,512,285279,97634.63907404825,lats,humaneval,gpt-4-turbo-2024-04-09,run1
file: `plot_data_0409.csv`
> 3004.765735387802,2971.620995283127,38189,67757,0,0,0,0,0,0,38189,67757,164,2.4145999999999996,18.321742288950013,18.11964021514102,232.859756097561,413.1524390243902,0.9329268292682927,0.00507,0.08415,0.012246432947847793,4.061424732208252,225.97824692726135,23.955165541329844,3.9302146434783936,225.8475103378296,23.880433944431896,12.465542912483215,85,1530,186.08711882826597,136,2295,351.1905534615651,234,3825,525.6739173052332,simple_incr_temp,humaneval,gpt-4-turbo-0409-5step,run1
file: `plot_data_0409.csv`
> 733.6338016986847,646.6928908824921,110474,28081,79685,9008,13818,1761,13470,11080,3501,6232,164,0.2770847,4.473376839626126,3.943249334649342,673.6219512195122,171.22560975609755,0.8536585365853658,7.82e-05,0.019336,0.004219935695564697,0.6142196655273438,42.65229654312134,7.436767385782527,0.2742323875427246,41.59201717376709,7.206242805672578,0.7482337951660156,381,2011,351.506578327081,10,1016,207.1525126854508,391,2832,541.9960223804445,simple_boosting,humaneval,l3_8b-gpt35-l3_70b-gpt4-0409,run1
limits: single run (run1) of five per configuration shown; HumanEval only; costs at the API prices used by the authors; the README warns that LATS .jsonl accuracy is wrong for interrupted-and-restarted runs and the .log files hold the correct numbers. Across all five runs (my aggregation, not in the source) the ordering holds: LATS mean cost 134.5 at 0.881 accuracy vs warming 2.45 at 0.932.

### 5. technique: Per-call cost accounting: every LLM call is logged as a JSON line with prompt/completion tokens, model and timing, and a script sums tokens from the log and prices them per 1M tokens.
file: `LLMDebugger/programming/logging_utils.py`
> if hasattr(record, "completion_tokens"):
>             log_record["completion_tokens"] = record.completion_tokens
file: `webarena/scripts/calc_total_cost.py`
> print(f"Total cost: ${prompt_tokens * (args.prompt_tokens_price/1000000) + completion_tokens * (args.completion_tokens_price/1000000)}")

### 6. instance: Benchmark results can hinge on unreported, per-condition harness choices: STeP tailors its prompt to each WebArena site, and LATS used different internal-test counts per model, learned only by asking the authors. (unmeasured)
file: `README.md`
> **Note:** The authors evaluate their agent on each WebArena site separately and modify the agent prompt based on the website of the given task.
file: `README.md`
> **Note:** We learned from correspondence with the original authors, that the number of internal test cases was set to 6 for GPT-3.5 and 4 for GPT-4, respectively.
