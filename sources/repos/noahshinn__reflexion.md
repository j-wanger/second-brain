---
repo: noahshinn__reflexion
url: https://github.com/noahshinn/reflexion
commit: 218cf0ef1df84b05ce379dd4a8e47f17766733a0
studied: 2026-11-16
files_read: [README.md, hotpotqa_runs/agents.py, hotpotqa_runs/prompts.py, hotpotqa_runs/notebooks/ReactQA.ipynb, hotpotqa_runs/root/ReAct/base/100_questions_5_trials.txt, hotpotqa_runs/root/ReAct/reflexion/100_questions_7_trials.txt, hotpotqa_runs/root/CoT/context/reflexion/100_questions_8_trials.txt, hotpotqa_runs/root/CoT/context/last_trial/100_questions_8_trials.txt, hotpotqa_runs/root/CoT/no_context/base/100_questions_5_trials.txt, hotpotqa_runs/root/CoT/no_context/reflexion/100_questions_5_trials.txt, hotpotqa_runs/root/CoT/no_context/last_trial/100_questions_6_trials.txt, hotpotqa_runs/root/CoT/no_context/last_trial_and_reflexion/100_questions_5_trials.txt, alfworld_runs/generate_reflections.py, alfworld_runs/alfworld_trial.py, alfworld_runs/run_reflexion.sh, programming_runs/reflexion.py, programming_runs/generators/py_generate.py, programming_runs/generators/generator_utils.py]
---
Code and run logs for the Reflexion paper (NeurIPS 2023): after a failed attempt the agent writes a short verbal self-reflection, which is kept in an episodic memory and placed in the prompt of its next try. Experiments cover HotPotQA (reasoning), AlfWorld and WebShop (decision-making) and HumanEval/MBPP/LeetCode (programming).

## Items

### 1. idea: An agent can improve across retries without weight updates by turning failure feedback into a short natural-language diagnosis and plan, stored and fed into the next attempt ("verbal reinforcement").
file: `programming_runs/generators/py_generate.py`
> PY_SELF_REFLECTION_CHAT_INSTRUCTION = "You are a Python programming assistant. You will be given a function implementation and a series of unit tests. Your goal is to write a few sentences to explain why your implementation is wrong as indicated by the tests. You will need this as a hint when you try again later. Only provide the few sentence description in your answer, not the implementation."
file: `alfworld_runs/generate_reflections.py`
>     query: str = f"""You will be given the history of a past experience in which you were placed in an environment and given a task to complete. You were unsuccessful in completing the task. Do not summarize your environment, but rather think about the strategy and path you took to attempt to complete the task. Devise a concise, new plan of action that accounts for your mistake with reference to specific actions that you should have taken. For example, if you tried A and B but forgot C, then devise a plan to achieve C with environment-specific actions. You will need this later when you are solving the same task. Give your plan after "Plan". Here are two examples:

### 2. finding: HotPotQA ReAct agent on 100 sampled questions: without reflection, 34 correct in every one of 5 trials; with Reflexion, 32 correct in trial 1, 51 after 5 trials and 53 after 7.
file: `hotpotqa_runs/root/ReAct/base/100_questions_5_trials.txt`
> Trial summary: Correct: 34, Incorrect: 56, Halted: 10
file: `hotpotqa_runs/root/ReAct/reflexion/100_questions_7_trials.txt`
> Trial summary: Correct: 32, Incorrect: 51, Halted: 17
file: `hotpotqa_runs/root/ReAct/reflexion/100_questions_7_trials.txt`
> Trial summary: Correct: 51, Incorrect: 35, Halted: 13
file: `hotpotqa_runs/root/ReAct/reflexion/100_questions_7_trials.txt`
> Trial summary: Correct: 53, Incorrect: 37, Halted: 9
file: `README.md`
> Each experiment consists of a random sample of 100 questions from the HotPotQA distractor dataset.
file: `hotpotqa_runs/agents.py`
>                                             model_name="gpt-3.5-turbo",
limits: one random sample of 100 questions, one run per configuration; default model in code is gpt-3.5-turbo (logs do not record the model); retries run only on questions judged wrong against the answer key, so the success signal is an oracle.

### 3. finding: Ablation on HotPotQA CoT with context: feeding back only the raw previous attempt went from 62 to 66 correct; adding self-reflections went from 61 to 75 correct over 8 trials. Without context, base went 32 to 33, last attempt 32 to 38, reflexion 32 to 40, last attempt plus reflexion 31 to 35.
file: `hotpotqa_runs/root/CoT/context/last_trial/100_questions_8_trials.txt`
> Trial summary: Correct: 62, Incorrect: 38
file: `hotpotqa_runs/root/CoT/context/last_trial/100_questions_8_trials.txt`
> Trial summary: Correct: 66, Incorrect: 34
file: `hotpotqa_runs/root/CoT/context/reflexion/100_questions_8_trials.txt`
> Trial summary: Correct: 61, Incorrect: 39
file: `hotpotqa_runs/root/CoT/context/reflexion/100_questions_8_trials.txt`
> Trial summary: Correct: 75, Incorrect: 25
file: `hotpotqa_runs/root/CoT/no_context/base/100_questions_5_trials.txt`
> Trial summary: Correct: 33, Incorrect: 67
file: `hotpotqa_runs/root/CoT/no_context/last_trial/100_questions_6_trials.txt`
> Trial summary: Correct: 38, Incorrect: 62
file: `hotpotqa_runs/root/CoT/no_context/reflexion/100_questions_5_trials.txt`
> Trial summary: Correct: 40, Incorrect: 60
file: `hotpotqa_runs/root/CoT/no_context/last_trial_and_reflexion/100_questions_5_trials.txt`
> Trial summary: Correct: 31, Incorrect: 69
file: `hotpotqa_runs/root/CoT/no_context/last_trial_and_reflexion/100_questions_5_trials.txt`
> Trial summary: Correct: 35, Incorrect: 65
file: `hotpotqa_runs/root/CoT/no_context/base/100_questions_5_trials.txt`
> Trial summary: Correct: 32, Incorrect: 68
limits: same 100-question sample, single run each, trial counts differ between configurations (5 to 8); the last_trial file named 8_trials holds 5 trial summaries; correctness judged against the answer key.

### 4. technique: Reflection memory is bounded: only the 3 most recent reflections for a task are passed into the next AlfWorld attempt and into the next reflection prompt; runs use 10 trials.
file: `alfworld_runs/alfworld_trial.py`
>     if len(memory) > 3:
>         env_history = EnvironmentHistory(base_prompt, ob, memory[-3:], [])
file: `alfworld_runs/generate_reflections.py`
>             if len(env['memory']) > 3:
>                 memory: List[str] = env['memory'][-3:]
file: `alfworld_runs/run_reflexion.sh`
>         --num_trials 10 \

### 5. technique: Previous-trial traces are fit to 1600 tokens by replacing the largest tool observations first with a placeholder, keeping the thought/action lines; an agent also halts when its prompt exceeds 3896 tokens.
file: `hotpotqa_runs/agents.py`
> def truncate_scratchpad(scratchpad: str, n_tokens: int = 1600, tokenizer = gpt2_enc) -> str:
>     lines = scratchpad.split('\n')
>     observations = filter(lambda x: x.startswith('Observation'), lines)
>     observations_by_tokens = sorted(observations, key=lambda x: len(tokenizer.encode(x)))
>     while len(gpt2_enc.encode('\n'.join(lines))) > n_tokens:
>         largest_observation = observations_by_tokens.pop(-1)
>         ind = lines.index(largest_observation)
>         lines[ind] = largest_observation.split(':')[0] + ': [truncated wikipedia excerpt]'
file: `hotpotqa_runs/agents.py`
>         return ((self.step_n > self.max_steps) or (len(self.enc.encode(self._build_agent_prompt())) > 3896)) and not self.finished

### 6. technique: For code, the agent writes its own unit tests (syntax-checked, randomly sampled), iterates reflect-and-rewrite against them, and only checks the hidden tests when internal tests pass or the last iteration is reached; the main loop requests 1 internal test.
file: `programming_runs/generators/generator_utils.py`
>     all_tests = parse_tests(output)  # type: ignore
>     valid_tests = [test for test in all_tests if is_syntax_valid(test)]
> 
>     return sample_n_random(valid_tests, max_num_tests)
file: `programming_runs/reflexion.py`
>                 tests_i = gen.internal_tests(item["prompt"], model, 1)
file: `programming_runs/reflexion.py`
>                 if is_passing or cur_iter == max_iters - 1:
>                     is_passing = exe.evaluate(
>                         item["entry_point"], cur_func_impl, item["test"], timeout=10)
