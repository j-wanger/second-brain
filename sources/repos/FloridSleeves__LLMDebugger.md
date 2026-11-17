---
repo: FloridSleeves__LLMDebugger
url: https://github.com/FloridSleeves/LLMDebugger
commit: 49ac191f181d47911cf38e5b9944fbbe6d4a6e60
studied: 2026-11-16
files_read: [README.md, programming/ldb.py, programming/run_ldb.sh, programming/generators/py_generate.py, programming/tracing/tracer.py]
---
LDB (ACL 2024 paper code) refines LLM-generated programs by running a failing test, segmenting the execution into basic blocks with intermediate variable values, and asking the model to judge each block before regenerating the code.

## Items

### 1. technique: Feed the model a runtime trace split into basic blocks with intermediate variable values, and ask for a per-block JSON verdict (block, correct, explanation) before it rewrites the code.
file: `README.md`
> It segments the programs into basic blocks and tracks the values of intermediate variables after each block throughout the runtime execution. This allows LLMs to concentrate on simpler code units within the overall execution flow, verify their correctness against the task description block by block, and efficiently pinpoint any potential errors.
file: `programming/generators/py_generate.py`
>                         content = feedback + "\nHere is the code execution trace block by block with the intermediate variable values. Please explain the execution FOR EACH BLOCK and answer whether this block is correct or not. If not, give an explanation on what is wrong. Please wrap your response into a JSON object that contains keys `block` with the name of each block, key `correct` with value False or True, and key `explanation` with an explanation on the bug. \nExample Answers:\n{\"block\": \"BLOCK-1\", \"correct\": \"True\", \"explanation\": \"The block initializes variable `a` and `b`.\"}\n{\"block\": \"BLOCK-2\", \"correct\": \"False\", \"explanation\": \"The block is incorrect because the code does not add the two integers together, but instead subtracts the second integer from the first. To fix this issue, we should change the operator from `-` to `+` in the return statement. This will ensure that the function returns the correct output for the given input.\"}"

### 2. technique: Trace budget: at block level keep at most 10 blocks (first and last halves), at line level 30; a single function-level trace over 30 lines keeps first 15 and last 15; variable dumps of 100+ chars keep first and last 50.
file: `programming/generators/py_generate.py`
>             if level == "line":
>                 max_num_blocks = 30
>             elif level == "function":
>                 max_num_blocks = 1
>                 block_lines = trace_blocks[0]
>                 print("313:", len(block_lines))
>                 if len(block_lines) > 30:
>                     trace_blocks[0] = block_lines[:15] + ["..."] + block_lines[-15:]
>             else:
>                 max_num_blocks = 10
>             if len(trace_blocks) > max_num_blocks:
>                 print("Sample trace block...")
>                 selected_blocks = trace_blocks[:int(max_num_blocks/2)] + trace_blocks[-int(max_num_blocks/2):]
file: `programming/tracing/tracer.py`
>         values = values if len(values) < 100 else (values[:50] + "..." + values[-50:])

### 3. technique: When a trace cannot be produced (timeout, execution failure, parse failure, or no blocks), the debugger falls back to plain feedback: the failed assertion plus the real execution output.
file: `programming/generators/py_generate.py`
>                 if trace_blocks == "*timeout*":
>                     print("The program exceeds the time limit!")
>                     msg = [Message(role = "user", content = f"Feedback: With the above function, the assertion is `{failed_test_string}` but the real execution output is `{real_test_output}`.")]

### 4. technique: Each iteration debugs one randomly chosen failing visible test, up to 10 iterations; hidden tests run only once the visible tests pass or the last iteration is reached, and tokens are counted per task.
file: `programming/ldb.py`
>             selected_test = failed_tests[random.randint(0,len(failed_tests)-1)] if len(failed_tests) >= 1 else None
file: `programming/ldb.py`
>             if is_passing or cur_iter == max_iters - 1:
file: `programming/run_ldb.sh`
>   --max_iters "10" \

### 5. finding: LDB on GPT-4o reaches 98.2% accuracy on HumanEval when debugging seed programs from Reflexion.
file: `README.md`
> 📢 We update [results](https://github.com/FloridSleeves/LLMDebugger/blob/main/results/ldb/humaneval/reflexion/gpt-4o-2024-05-13.jsonl) of LDB on GPT-4o. It achieves accuracy of **98.2%** based on seeds from Reflexion!
limits: gpt-4o-2024-05-13 only, seeds from Reflexion, HumanEval only; the README states no trial count or baseline for this update (the paper PDF holds the full tables).
