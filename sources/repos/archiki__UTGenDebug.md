---
repo: archiki__UTGenDebug
url: https://github.com/archiki/UTGenDebug
commit: 03bc690c28b6331e7ff0131cb001dab66f4e546f
studied: 2026-11-16
files_read: [README.md, utils.py, mbpp_utdebug.py, assets/README.md]
---
Evaluation code for UTGen/UTDebug (Prasad et al. 2025): an LLM generates unit tests (input plus expected output) for buggy code, and a multi-round debugging loop uses failing generated tests as feedback. The repo holds the pipeline, not the training code or reported numbers.

## Items

### 1. technique: Generated unit-test outputs are made reliable by self-consistency: the expected output is resampled 8 times (temperature 0.8) and kept only if the top answer gets at least 0.5 of the votes.
file: `mbpp_utdebug.py`
> parser.add_argument('--filter-vote', type=float, default=0.5)
>     parser.add_argument('--num-votes', type=int, default=8)
file: `mbpp_utdebug.py`
> sc_sampling_params = SamplingParams(temperature=0.8, top_p=0.9, n=1, max_tokens=2048, stop=STOP_WORDS[args.model])
file: `mbpp_utdebug.py`
> if results_sort[0][1] >= filter_vote:
>                     unit_output = vote_lookup[results_sort[0][0]][0]
>                 else: 
>                     unit_output = None
>                     continue

### 2. technique: Backtracking guards against noisy test feedback: if an edit lowers the pass rate on the generated tests that drove it, the debugger reverts to the previous code and does not add that feedback turn.
file: `mbpp_utdebug.py`
> ### The unit test in the feedback was not improved
>                     ### switching to code from the last round
>                     if debug_pass.count(PASS)/num_debug_units < debugging_tracker[task]['pass_rate']:
>                         code = problem_lookup[task]['code']
>                         to_backtrack = True

### 3. technique: The adversarial test-generation prompt tells the model the code is incorrect and has it first state an error-pattern hypothesis, then write a valid, faithful test that breaks the code.
file: `utils.py`
> The code solution I have provided to you is **incorrect**. Your job is to give feedback by generating a unit test that 
file: `utils.py`
> 3. **Breaks** the given code, i.e., does **not** execute to the **correct** output and brings out its mistakes and vulnerabilities.
file: `utils.py`
> Error Pattern: <an identified pattern of inputs that yields erroneous or incorrect outputs>

### 4. technique: Debug feedback is one failing generated test (input, actual output, expected output) appended as a user turn, and tests are regenerated for every task whose code was edited in the previous round.
file: `mbpp_utdebug.py`
> unit_regenerate_prompt = '''The above code is incorrect and does not pass the testcase.
> Input: {wrong_testcase_input}
> Output: {wrong_testcase_output}
> Expected: {wrong_testcase_expected}
file: `mbpp_utdebug.py`
> print(colored(f"Last turned yielded {len(edited_problems['task_id'])} edited codes, deleting those UTs", 'yellow'))

### 5. idea: Judge LLM-generated tests on two separate axes, whether the input breaks the buggy code (attack rate) and whether the expected output is correct (output accuracy), plus their intersection.
file: `README.md`
> a script to evaluate attack rate, output accuracy, and acc $\cap$ attack on three debugging datasets: HE+Fix, MBPP+Fix, and MBPP+Fix (Hard).
