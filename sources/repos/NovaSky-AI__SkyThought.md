---
repo: NovaSky-AI__SkyThought
url: https://github.com/NovaSky-AI/SkyThought
commit: 0d190f11fd8e885bbe113aeccacba5ccde5b1102
studied: 2026-11-16
files_read: [README.md, skythought/test-time-scaling/README.md, skythought/test-time-scaling/live_code_bench_program.py, recipes/sky-t1-preview/README.md, recipes/sky-t1-flash/README.md, recipes/sky-t1-7b/README.md, skythought/evals/README.md, skythought/evals/base_instruct_evals.md, skythought/evals/models/model_configs.yaml, scripts/response_rewrite.py, scripts/prompts.py, skythought/evals/scoring/livecodebench/livecodebench_util.py, skythought/evals/scoring/taco/taco_util.py]
---
Berkeley Sky Lab's open recipes for training and evaluating reasoning models (Sky-T1 series), plus an evaluation/data-generation library and the S* test-time-scaling framework for code generation (parallel sampling, execution-feedback self-debugging, and test-grounded candidate selection).

## Items

### 1. technique: Self-debug loop appends each round's code and public-test execution feedback to the prompt (context "all"), or keeps only the latest attempt (context "last"); stops early once all public tests pass.
file: `skythought/test-time-scaling/live_code_bench_program.py`
>                         if self.context == "all": 
>                             if not self.ablation_qwq_vanilla_without_reasoning:
>                                 prompt_with_trace += f"\n [Round {r} Reasoning]: {pred.reasoning} \n"
>                             prompt_with_trace += f"\n [Round {r} Generated code]: {pred.code} \n"
>                             prompt_with_trace += (f"[Round {r} Test Feedback]: {feedback_string}")
>                         elif self.context == "last":
>                             prompt_with_trace = prompt + f"\n [Round 0 Generated code]: {pred.code} \n"
>                             prompt_with_trace += (f"[Round 0 Test Feedback]: {feedback_string}")
file: `skythought/test-time-scaling/live_code_bench_program.py`
> class SelfDebug(dspy.Signature):
>     prompt = dspy.InputField(format=str)
>     code = dspy.OutputField(
>         desc="Here is the past history of your code and the test case feedback. Please reason why your code fail in the last round, and correct the code. Do not write non-code content in the code field.", max_length=2048

### 2. technique: After public tests pass, the agent fixes model-generated tests one at a time; already-passing tests become anchors, and any edit that breaks an anchor or fails to fix the target test is rolled back to the saved prompt and code.
file: `skythought/test-time-scaling/live_code_bench_program.py`
>                         # Check whether the newly updated code passed all the anchor
>                         anchor_break, anchor_feedback_string = self.get_anchor_break_and_feedback(prompt, pred, extracted_tests, public_test_acc, feedback_string, generated_test_anchors)
>                         # if anchor break, roll back to the previous code
file: `skythought/test-time-scaling/live_code_bench_program.py`
>                         if anchor_break or not result[0]:
>                             # print(f"Task {task_id} (sample {n}) anchor breaks or fail to fix the last code in round {r}, roll back to the previous code.")
>                             prompt_with_trace = prompt_with_trace_anchor
>                             # pop the last generated test
>                             # restore the last prediction
>                             pred = dspy.Prediction(code=zipped_history[n][-1][0])

### 3. technique: Candidate selection clusters public-test-passing samples by their outputs on each generated test input, then has an LLM judge compare clusters pairwise given code plus execution output; the cluster with a unique top score gains a point per test.
file: `skythought/test-time-scaling/live_code_bench_program.py`
>             # For each response, we form a consensus group and let LLM to decide which work the best
>             consensus_groups = defaultdict(list)
>             for j in range(len(feedbacks)):
>                 assert len(feedbacks[j][i]) == 1
>                 consensus_groups[str(feedbacks[j][i][0])].append(j)
file: `skythought/test-time-scaling/live_code_bench_program.py`
>             desc="Given the prompt, an AI have generated two candidates. You will be provided with the code of each candidate, and the execution result of the same given input. Utilize the provided samples and execution output to compare these two candidates carefully, and return the index of the best sample (0 for the first sample, 1 for the second sample, 2 if they are equally good/bad). Hint: These samples can be tricky! First analyze the problem yourself, then analyze the solutions."
file: `skythought/test-time-scaling/live_code_bench_program.py`
>         if np.max(score) == 0: # the previous procedure breaks, we fall back to pairwise comparison on code.
>             max_sample_index = self.find_maximum_score_bt(prompt, samples)

### 4. technique: Pairwise LLM judging is run twice with the candidates swapped; a win counts only if both orders agree, a tie only if both say tie, and inconsistent verdicts score 0 for both (position-bias control).
file: `skythought/test-time-scaling/live_code_bench_program.py`
>         if (choice[0] == 0 and choice[1] == 1): # i wins
>             return 1, 0
>         elif (choice[0] == 1 and choice[1] == 0): # j wins
>             return 0, 1
>         elif (choice[0] == 2 and choice [1] == 2): # tie
>             return 0.5, 0.5
>         else: # inconsistent
>             return 0, 0

### 5. technique: To separate two candidate programs, an LLM is shown both and asked to synthesize test inputs where one may fail and the other succeed; both are executed on them and the judge sees the outputs.
file: `skythought/test-time-scaling/live_code_bench_program.py`
>             desc="Generate a complete set of potential input and output pair to test the two given AI-generated solutions to the coding problem.  Assume input will be used via stdin and output is caputred stdout. Include (1) Cases where one implementation may fail but the other succeeds. (2) Edge cases, such as empty string or arrays, (3) Complex and diffucult inputs, but make sure do not include very long inputs. (4) Other ones that can maximize the chance of catching a bug. Do not give anything else than the input output pair, in the format of Input: input Output: output."
file: `skythought/test-time-scaling/live_code_bench_program.py`
>         llm_generated_tests = generate_tests_for_one_example(example,generation_fun=llm_generate_tests_reflect, completions= [sample_a, sample_b], num_test_suites=1, judge_lm=self.judge_lm)

### 6. technique: To cut overthinking, an LLM splits a correct reasoning trace into separate lines of thought, each is graded, and the trace is truncated at the first correct solution (FCS), optionally keeping one more reflection.
file: `scripts/response_rewrite.py`
>   Your objective is to identify these separate lines of thought and add the separator string '#####' between the separate lines of thought.
file: `scripts/response_rewrite.py`
>         # Build FCS (First Correct Solution)
>         fcs_idx = scores.index(True)
file: `recipes/sky-t1-flash/README.md`
> Specifically, from the generated responses, we picked the shortest correct response as the positive example and the longest correct response as the negative example.

### 7. finding: Long-reasoning SFT (Sky-T1-32B-Preview) scored below its base Qwen-2.5-32B-Instruct on function calling (BFCL-v3 53.18 vs 58.92) and IFEval (75.79 vs 78.74); QwQ scored 17.41 on BFCL-v3.
file: `README.md`
> | Metric | Sky-T1-32B-Preview | Qwen-2.5-32B-Instruct | QwQ-32B-Preview | Eval Implementation |
file: `README.md`
> | IFEval | 75.79 | **78.74** | 42.51 | [lm_eval](https://github.com/EleutherAI/lm-evaluation-harness) |
file: `README.md`
> | BFCL-v3 | 53.18 | **58.92** | 17.41 | [BFCL](https://github.com/ShishirPatil/gorilla/tree/main/berkeley-function-call-leaderboard) |
file: `skythought/evals/base_instruct_evals.md`
> All the benchmarks were run on a 8xH100 machine with the `vllm` backend. If you're running on a different device, make sure to tweak `tensor_parallel_size` and if needed the `batch_size` arguments.  Expect some variance in scores (+/- 1%) for different evaluation settings (ex: `tensor_parallel_size`)
limits: single run per benchmark reported; authors expect +/- 1% variance across evaluation settings; QwQ used a corrected revision (refs/pr/58); BFCL needed an external PR for QwQ and Sky-T1 support.

### 8. finding: In half precision, eval scores of reasoning models shift with batch size by "a few percentage points", and also with tensor parallelism and vLLM version; the authors recommend float32 eval to make results robust.
file: `skythought/evals/README.md`
> - vLLM settings:  With vLLM, we’ve also noticed that at half-precision, different batch sizes can affect downstream evaluation results by a few percentage points. Further, different tensor parallelism settings can also change results in half-precision.
file: `skythought/evals/README.md`
>  We recommend to run evaluation benchmarks at full precision, i.e float32 to avoid this. In full-precision, evaluation results should be robust to changes in batch size, tensor parallel size, version differences, etc.
limits: none stated (no run counts, models or exact deltas given; observational).

### 9. instance: Model-generated code is executed under a "reliability guard" that nulls destructive functions (os.kill, os.system, exit), explicitly documented as not a security sandbox. (unmeasured)
file: `skythought/evals/scoring/livecodebench/livecodebench_util.py`
>     This function is NOT a security sandbox. Untrusted code, including, model-
>     generated code, should not be blindly executed outside of one. See the
file: `skythought/evals/scoring/livecodebench/livecodebench_util.py`
>     os.kill = None
>     os.system = None

### 10. idea: Distillation data for reasoning should be rejection-sampled against a verifier: generate from a teacher, score correctness automatically, and keep only correct traces.
file: `recipes/sky-t1-preview/README.md`
> We curate the data mixture to cover diverse domains that require reasoning, and a reject sampling procedure to improve the data quality.
file: `recipes/sky-t1-preview/README.md`
> This will overwrite the `results.json` files and add a `"correctness"` entry to each model response. 
