---
repo: nju-websoft__PairCoder
url: https://github.com/nju-websoft/PairCoder
commit: ac7ce88c85236cf1260c917397439beb795a4896
studied: 2026-11-16
files_read: [README.md, src/settings/configuration.toml, src/gen/pair_programming.py, src/gen/navigator/decide_direction.py, src/gen/navigator/generate_possible_solutions.py, src/gen/navigator/prompt/analyze_test_failure.toml, src/gen/utils.py, src/gen/driver/test_code_on_cases.py]
---
PairCoder is the code for an ASE 2024 paper: a two-agent code generator where a Navigator proposes, picks and redirects solution plans and a Driver writes, tests and fixes code against public tests. The repo reports no numbers; results are in the paper.

## Items

### 1. technique: Planner/executor split on every repair: after a static-analysis or test failure, the Navigator first diagnoses the error and writes fix steps, then the Driver edits the code; total code generations are capped at 10.
file: `src/gen/pair_programming.py`
>                             problem = await navigator.analyze_code_errors(self, problem, prompt_type='runtime')
>                             problem = await driver.fix_code_errors(self, problem, prompt_type='runtime')
file: `src/settings/configuration.toml`
> max_coding_count = 10 
file: `src/gen/navigator/prompt/analyze_test_failure.toml`
> what_went_wrong: |
>   ...
> fixed_flow: |
>   ...

### 2. technique: Stall detection switches plans: if the newest attempt's code or its error string equals any earlier attempt under the same plan, the agent abandons the plan instead of fixing again.
file: `src/gen/navigator/decide_direction.py`
>         for attempt in prev_attempts:
>             if cur_code == attempt['code']:
>                 return True
>             if cur_error == attempt['run_results']['error_str']:
>                 return True
file: `src/gen/pair_programming.py`
>                         if if_decision and decisionMaker.should_switch_plan(problem):
>                             logger.info(f"[NAVIGATOR] think should change plan:{plan}")
>                             break

### 3. technique: Plan diversity by clustering: candidate solution plans are embedded, k-means groups them into 3 clusters, and the plan nearest each centroid becomes one of up to 3 plans to try.
file: `src/gen/navigator/generate_possible_solutions.py`
>                 cluster_results = cluster(self, problem['s_possible_solutions'])
>                 problem['cluster_results'] = cluster_results
>                 problem['representative_solutions'] = [problem['s_possible_solutions'][cen] for cen, _ in cluster_results]
file: `src/gen/navigator/generate_possible_solutions.py`
>         distances = [np.linalg.norm(embedding - cluster_center) for embedding in cluster_embeddings]
>         representative_index = np.argmin(distances)
file: `src/settings/configuration.toml`
> num_clusters=3
file: `src/settings/configuration.toml`
> max_plan_attempts=3

### 4. technique: When the budget runs out without a passing attempt, the agent returns the attempt whose test output is closest to expected (numeric absolute difference, else count of mismatched lines), not the last one.
file: `src/gen/driver/test_code_on_cases.py`
>                     d_tot += np.sum(np.abs(t1 - t2))
>                 except:
>                     t1 = np.array(actual)
>                     t2 = np.array(expected)
>                     if t1.size == 0:
>                         return float('inf')
>                     d_tot += np.sum(t1 != t2)
file: `src/gen/utils.py`
>             if attempt['run_results']['d_tot'] < best_d:
>                 best_d = attempt['run_results']['d_tot']
>                 best_solution = attempt['code']

### 5. technique: A cheap static-analysis gate runs before tests, and its fix loop stops when the same error string comes back a second time.
file: `src/gen/pair_programming.py`
>                             success, error_str = driver.analyze_code_from_string(problem['code_recent_solution'])
file: `src/gen/pair_programming.py`
>                                 prev_error_strs.append(error_str)
>                                 if prev_error_strs.count(error_str) > 1:
>                                     break
