---
repo: LLM4SoftwareTesting__TestEval
url: https://github.com/LLM4SoftwareTesting/TestEval
commit: 6f67dee71de6ccda1767b8c219a93f4ae0a7ce90
studied: 2026-11-16
files_read: [README.md, prompt/system.txt, prompt/system_exec.txt, prompt/template_base.txt, prompt/template_line.txt, prompt/template_branch.txt, prompt/template_path.txt, prompt/line_oneshot_gencond.txt, prompt/line_oneshot_gentest.txt, prompt_utils.py, data_utils.py, generate_cov_openai.py, gen_linecov_cot_openai.py, eval_overall.py]
---
Benchmark code and data for evaluating LLMs at generating unit tests for 210 LeetCode Python programs, scored by execution and line/branch/path coverage. The paper's numbers are not in the repo.

## Items

### 1. technique: To get N diverse outputs, keep one conversation and after each test append it plus a "must be different, cover different statements and branches" turn, instead of sampling N independent completions
file: `generate_cov_openai.py`
>    template_append="Generate another test method for the function under test. Your answer must be different from previously-generated test cases, and should cover different statements and branches."
file: `generate_cov_openai.py`
>        messages.append({"role": "assistant", "content": generated_test})
>         messages.append({"role": "user", "content": template_append})

### 2. technique: Two-step targeted generation: the model first writes the conditions that make a target line execute (with line-number comments in the code), then a test satisfying those conditions; the code's main loop uses two separate calls, not the defined multi-turn helper
file: `gen_linecov_cot_openai.py`
>            prompt_cond=prompt_template_cond.format(program=code_input, targetline=lineno)
>             generated_cond=generate_completion(args,prompt_cond,system_message)
>             prompt_test=prompt_template_test.format(func_name=func_name, program=code_input, conditions=generated_cond)
>             generated_test=generate_completion(args,prompt_test,system_message)
file: `prompt/line_oneshot_gencond.txt`
> Identify when executing funtion twoSum, what conditions need to be satisfied if line 12 is to be executed.

### 3. technique: Execution-based grading of generated tests: compile for syntax, exec under a 5-second alarm where an AssertionError still counts as executable, then measure coverage with pytest-cov and average coverage@k over random groups of k passing tests
file: `eval_overall.py`
> def execute(test_code,timeout=5):
>     """try to execute test code"""  
>     try:
>         exec_globals = {}
>         with TimeoutHandler(timeout):
>             exec(test_code, globals()) 
>             return True
>     except AssertionError: #assertionerror is considered as executable
>         return True
file: `eval_overall.py`
>            cov_command_prefix=['pytest', '--cov=under_test', '--cov-branch', '--cov-report=json:coverage.json']
file: `eval_overall.py`
>    random.shuffle(passed_tests)
>     if len(passed_tests)>=k:
