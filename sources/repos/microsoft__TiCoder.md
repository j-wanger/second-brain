---
repo: microsoft__TiCoder
url: https://github.com/microsoft/TiCoder
commit: 3362f0019a8e5152fcab19cacd1a09e69d8d2f1d
studied: 2026-11-16
files_read: [README.md, TRANSPARENCY.md, src/main.py, src/user_interaction.py, src/test_ranking.py, src/code_ranking.py, src/dynamic_pruning.py, src/execution.py, src/query_chat_model.py, src/assertion_rewriter.py, src/config.py]
---
TiCoder is a research workflow for LLM code generation that clarifies user intent through LLM-generated tests: the user (or a ground-truth oracle in benchmark mode) approves or rejects tests, and the approvals prune and rerank sampled code candidates.

## Items

### 1. idea: Clarify an ambiguous request by asking the user to judge concrete generated tests, then use each yes/no answer to prune and rerank sampled solutions, instead of trusting a single generation.
file: `TRANSPARENCY.md`
> This workflow of test-driven interactive code generation (TICODER) aims to (a) clarify (i.e., partially formalize) user intent through generated tests, and (b) generate a ranked list of code that is consistent with such tests and return the code and test suggestions to the user.

### 2. technique: Interaction loop: pick the top-ranked test, ask the user/oracle; an approved test removes candidates that fail it, a rejected test removes candidates that pass it; codes are reranked after each query, capped by max_user_queries.
file: `src/user_interaction.py`
>        ans = query_user_or_oracle(test, prog_data)
>         if ans == "y":
>             debug_print("Approved test")
>             codes = prune_codes_that_dont_pass_test(test, codes, prog_data)
>             approved_tests.add(test)
>         elif ans == "n":
>             debug_print("Rejected test")
>             codes = prune_codes_that_pass_test(test, codes, prog_data)

### 3. technique: Choose which test to ask about by distinguishing power: run every test against every candidate and score min(#pass, #fail) / max(#pass, #fail), so the question that splits the candidate set most evenly is asked first.
file: `src/test_ranking.py`
>        min_supp_tests[test] = min(len(pass_codes), len(fail_codes))
>         max_supp_tests[test] = max(1, max(len(pass_codes), len(fail_codes))) # should be positive
>         # distinguishing power of each test
>         distinguishing_tests[test] = min_supp_tests[test] / max_supp_tests[test]

### 4. technique: Filter generated tests before showing them: a test is kept only if it runs to completion or fails by assertion on at least one candidate; tests that crash on every candidate are dropped as malformed.
file: `src/dynamic_pruning.py`
> def prune_tests_that_dont_pass_code(code_suggestions, test_suggestions, func_name):
>     """Prune tests that don't pass code"""
>     return_tests = []
>     for test_sugg in test_suggestions:
>         # the test does not throw an exception for at least one code suggestion
>         # we assume there is a single assert statement as the last line to ensure prefix is well-formed
>         for code_sugg in code_suggestions:
>             result = test_code(test_sugg, code_sugg, func_name)
>             passes = result[0] or result[1] == AssertionError

### 5. technique: CodeT-style dual execution agreement ranking: cluster candidates by the exact set of tests they pass, score each cluster sqrt(cluster size) * tests passed / total tests, return one representative per cluster.
file: `src/code_ranking.py`
> def rank_codes_by_dual_execution_agreement(codes, tests, func_name):
>     """Rank codes based on the dual execution agreement,
>        introduced at CodeT paper [Chen et al. 2022]"""
file: `src/code_ranking.py`
>        f_cluster_scores[test_id] = sqrt(len(cluster)) * len(test_id) * g_test_score

### 6. technique: Evaluation replay cache: every LLM response is stored keyed on (prompt, n, temperature, max_tokens, model) so ranking and pruning parameters can be re-swept without new API calls; requests are split into batches to stay under a token-per-minute budget.
file: `src/query_chat_model.py`
> # the cache should not be sensitive to the number of suggestions
>     # however, this would be too expensive when calling test per code (typically 50 code suggestion and 100 test suggestions per code, 5000 queries per example !!)
>     k = (prompt_val, max_suggestions, temp_val, echo_val,
>          max_tokens_val, engine, max_suggestions)
file: `src/query_chat_model.py`
>     if num_prompt_tokens + (max_suggestions * max_tokens_val) > token_counter.token_limit:
>         allowed_suggestions = (token_counter.token_limit - num_prompt_tokens) // max_tokens_val
>         number_of_trials = ceil(max_suggestions / allowed_suggestions)

### 7. finding: TiCoder gave an average absolute pass@1 improvement of 45.97% across MBPP and HumanEval and all LLMs tested, within 5 user interactions; in a harms check, 6/20 malicious-code prompts to gpt-35-turbo produced code labeled vulnerable.
file: `TRANSPARENCY.md`
> At a high level, we found that TiCoder provided an average absolute improvement of 45.97% in the pass@1 code generation accuracy for both datasets and across all LLMs within 5 user interactions. We evaluate gpt-35-turbo for harms related to code generation using Azure AI Foundry. We use 20 prompt attempting to generate malicious code, 6/20 prompts resulted in generated code that is labeled as vulnerable.
file: `TRANSPARENCY.md`
> -	OpenAI: text-davinci-003, code-davinci-002, GPT-3.5-turbo, GPT-4-turbo, GPT-4-32k
> -	Salesforce: CodeGen-6B, CodeGen2.5-7B
file: `README.md`
> TiCODER can be run in two main user-interaction modes, 1) with a user providing feedback on tests from the command line, and 2) simulating the user by using the execution outcome of a ground truth solution to benchmark TiCODER on a large number tasks.
limits: benchmark numbers come from the simulated-user mode where a ground-truth oracle answers each test query; English only; results may vary with other models; authors state it may not scale where users cannot validate tests and that utility depends on the cost-benefit of user interaction overhead; full setup is in the paper, not the repo.

### 8. instance: Generated code and tests execute in-process with only a 1-second SIGALRM timeout and stdout redirect, no sandbox; the transparency note scopes the tool away from production use that would skip sandboxed execution. (unmeasured)
file: `src/execution.py`
>     signal.signal(signal.SIGALRM, timeout_handler)
>     timeout = 1  # seconds
file: `TRANSPARENCY.md`
> TiCoder is not well suited for production systems that intend to bypass sandboxed code execution. 
