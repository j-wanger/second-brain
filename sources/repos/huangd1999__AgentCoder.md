---
repo: huangd1999__AgentCoder
url: https://github.com/huangd1999/AgentCoder
commit: d8538d63675c2b805855e6deb7ddc39fefb5723d
studied: 2026-11-16
files_read: [README.md, scripts/run.sh, src/programmer_humaneval.py, src/test_designer_humaneval.py, src/test_executor_humaneval.py, src/programmer_mbpp.py, src/test_executor_mbpp.py, prompts/humaneval_prompt_update.txt, prompts/test_designer_humaneval_prompt.txt, prompts/test_designer_humaneval_prompt_update.txt]
---
Research code for AgentCoder, a three-role code-generation pipeline (programmer, test designer, test executor) evaluated on HumanEval and MBPP with gpt-3.5-turbo-1106. No results are reported in the repo itself; only the scripts, prompts and generated datasets.

## Items

### 1. technique: Sample 5 candidate programs and 10 independently generated test sets, run every candidate against every test set, keep the candidate passing the most; freeze a task once 3 or more test sets pass.
file: `src/programmer_humaneval.py`
> def fetch_completion(data_entry, model,lg,times = 5):
file: `src/test_designer_humaneval.py`
> def fetch_completion(data_entry, model, lg,times=10):
file: `src/test_executor_humaneval.py`
>         max_correct = max(correct_list)
>         idx = correct_list.index(max_correct)
file: `src/test_executor_humaneval.py`
>             if max_correct >= 3: # GPT-3.5-turbo-1106's test case accuracy is about 67%. So we choice 60% as the bar.
>                 i = futures.index(future)
>                 dataset[i]["completion"] = dataset[i]["completion_list"][idx]
>                 dataset[i]["need_reproduce"] = False

### 2. idea: When the generated tests are themselves unreliable, set the acceptance bar from the measured accuracy of the test generator rather than demanding all tests pass.
file: `src/test_executor_humaneval.py`
>             if max_correct >= 3: # GPT-3.5-turbo-1106's test case accuracy is about 67%. So we choice 60% as the bar.

### 3. instance: Tests are written by a separate agent that sees only the specification, not the candidate code, so the tests are not biased toward the implementation (unmeasured).
file: `README.md`
> - **Independent Test Case Generation**: The test designer agent generates diverse and objective test cases independently, ensuring comprehensive testing of the generated code.
file: `src/test_designer_humaneval.py`
> **Input Code Snippet**:
> ```python
> {prompt}
> ```

### 4. instance: README describes executor feedback to the programmer, but the shipped HumanEval and MBPP loops only resample; the error-feedback fix_bug prompt exists but call_fix_bug submits fetch_completion instead (unmeasured).
file: `README.md`
> - **Iterative Code Refinement**: The test executor agent executes the generated test cases against the code and provides feedback to the programmer agent for iterative code refinement.
file: `src/programmer_mbpp.py`
>             "Please re-completion the code to fix the error message. "+
file: `src/programmer_mbpp.py`
> def call_fix_bug(dataset, model,lg):
>     print("Fixing bug...")
>     with ThreadPoolExecutor() as executor:
>         future_to_entry = {executor.submit(fetch_completion, copy.deepcopy(entry), model, lg): entry for entry in tqdm(dataset)}

### 5. instance: The test-designer prompt asks for Basic, Edge and Large Scale test categories, but the HumanEval script loads the "_update" prompt that drops those category instructions (unmeasured).
file: `prompts/test_designer_humaneval_prompt.txt`
> **Role**: As a tester, your task is to create comprehensive test cases for the incomplete function. These test cases should encompass Basic, Edge, and Large Scale scenarios to ensure the code's robustness, reliability, and scalability.
file: `src/test_designer_humaneval.py`
> prompt_path = "./prompts/test_designer_humaneval_prompt_update.txt"
