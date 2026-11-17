---
repo: osf__tgen-e3jy6
url: none (directory has no .git of its own; `git remote get-url` resolves to the enclosing research repo https://github.com/j-wanger/na-na-research.git)
commit: none (enclosing repo HEAD 7f6ffb015718eef75c5dde3d38a4c5c5e7bf2cd3)
studied: 2026-11-16
files_read: [readme.md, x/readme.md, x/config.toml, x/ai.py, x/main.py]
---
Code and run data for the ASE paper "Test-Driven Development and LLM-based Code Generation" (OSF archive): a pipeline that generates Python solutions with GPT-4-Turbo/Llama-3 on HumanEval/MBPP (EvalPlus) and CodeChef, staging prompt-only, prompt-plus-tests, then test-feedback remediation. The paper's numbers are not in the repo; only raw JSON outputs are.

## Items

### 1. technique: Escalating generation stages: prompt alone, then prompt plus tests, then up to ARBITRARY_LIMIT = 4 remediation rounds fed with test failure output; each stage verified before escalating.
file: `x/main.py`
> def basic_gen_verify(ai: AI, report, problems, expected_output):
>     if not test_increment_mode:
>         # First check if prompt alone passes
file: `x/main.py`
> ARBITRARY_LIMIT = 4
> MEM_MATCH_LIMIT = 2
file: `x/main.py`
>         if cur_level > ARBITRARY_LIMIT or status:
>             return report

### 2. technique: Stall detection in the repair loop: failing test cases per round are kept in a test memory, and the loop stops with "AI FAILED RESOLUTION" when the same cases fail MEM_MATCH_LIMIT = 2 rounds running.
file: `x/main.py`
>         ai.test_memory[cur_level] = failing_cases
>         # n = MEM_MATCH_LIMIT
>         # check if the last n levels have the same failing cases
>         if cur_level > MEM_MATCH_LIMIT and cur_level - MEM_MATCH_LIMIT - 1 in ai.test_memory:
>             for i in range(0, MEM_MATCH_LIMIT):
>                 if ai.test_memory[cur_level - i] != failing_cases:
>                     break
>                 elif i == MEM_MATCH_LIMIT - 1:
>                     logger.warning(f"{report['key']}: Test case {failing_cases} is failing repeatedly")
>                     return messages, "AI FAILED RESOLUTION"

### 3. technique: Split critic and fixer with condensed context: a critic call diagnoses the failure but may not write code or change tests; the fixer then sees only system prompt, original request, last attempt, failure text and the critique.
file: `x/main.py`
>             ai.fsystem("You are an expert Python programmer, your job is to look at code and reason why it doesn't work as intended. Once you reason why it doesn't work, you will provide a prompt that highlights the key points that need to be fixed in the code. You will not write the code yourself. IMPORTANT: Tests cannot be modified. Never make a suggestion outside the scope of modifying the solution code snippet"),
file: `x/main.py`
>         relevant_messages = [messages[1]] + [messages[-1]]
file: `x/main.py`
>             condensed_messages = ai.next(
>                 [messages[0]]+relevant_messages,
>                 ret_prompt + "\n\n" + alt_messages[-1]["content"],

### 4. instance: Tests given to the generator are framed as a specification check, with an explicit instruction not to code to the tests, to curb test overfitting (unmeasured).
file: `x/main.py`
>                 3. Do not attempt to programmatically verify the tests. The test should not be part of the generated code in any way.
>                 4. Do not write code in order to satisfy the tests, primarily focus on satisfying the prompt.

### 5. technique: Per-stage token and cost accounting: every LLM call records actual prompt/completion tokens, cost, finish reason and full messages into the per-problem report, with a running total cost.
file: `x/ai.py`
>         stage_cost = report[stage]["actual_input_consumption"] * self.input_cost + report[stage]["actual_output_consumption"] * self.output_cost
>         self.current_cost += stage_cost
