---
repo: LeapLabTHU__Absolute-Zero-Reasoner
url: https://github.com/LeapLabTHU/Absolute-Zero-Reasoner
commit: 484afa480c8f6fd77faa3d35451f24f287f58ee1
studied: 2026-11-16
files_read: [README.md, absolute_zero_reasoner/configs/azr_ppo_trainer.yaml, absolute_zero_reasoner/rewards/reward_managers.py, absolute_zero_reasoner/utils/code_utils/checks.py, absolute_zero_reasoner/utils/code_utils/python_executor.py, absolute_zero_reasoner/data_construction/prompts.py]
---
Absolute Zero Reasoner is the training code for a self-play RL method in which one LLM both proposes code-reasoning tasks (deduction, abduction, induction) and solves them, with a Python executor serving as the verifier for both roles, using no curated training data.

## Items

### 1. idea: A code executor can act as the single source of ground truth for a self-improving model: it validates proposed tasks and checks solutions, replacing human-curated data and learned reward models.
file: `README.md`
> 1. <span style="color:#EF8E8D"><b>PROPOSE</b></span>: The model generates reasoning tasks from abduction, deduction, and induction types. Tasks are validated with Python execution and assigned a learnability reward.
> 2. <span style="color:#5755A3"><b>SOLVE</b></span>: The model then attempts to solve these self-generated tasks. Solutions are verified through Python execution, receiving an accuracy reward.

### 2. technique: Learnability reward for task proposals: the solver is sampled n_samples=8 times per task; the proposer gets 1 minus the solve rate, or 0 if no sample solves it, so trivial and impossible tasks both score 0.
file: `absolute_zero_reasoner/rewards/reward_managers.py`
>             if self.generation_reward_config.generation_accuracy_convertion == 'one_minus':
>                 rewards[uid]['accuracy'] = (1 - accuracies[uid]) if accuracies[uid] > 0 else 0.0
file: `absolute_zero_reasoner/configs/azr_ppo_trainer.yaml`
>     n_samples: 8
file: `absolute_zero_reasoner/rewards/reward_managers.py`
>         accuracies = {uid: 1.0 for uid in invalid_uids} # for invalid uids, we give maximum accuracy to the model

### 3. technique: Self-generated tasks are rejected unless they pass execution checks: AST-based banned-import filtering (random, time, datetime, subprocess, os.environ, etc.) and a determinism check that reruns the code and compares output hashes.
file: `absolute_zero_reasoner/utils/code_utils/checks.py`
> def check_determinism(code: str, inputs: str, executor, prev_output: str = None, n_runs: int = 1):
>     """expects an executor that outputs string output and status"""
>     all_outputs = set()
>     if prev_output is not None:
>         hash = hashlib.md5(str(prev_output).encode()).hexdigest()
>         all_outputs.add(hash)
>     for _ in range(n_runs):
>         result = executor.run_code(code, inputs)[0]
>         hash = hashlib.md5(str(result).encode()).hexdigest()
>         all_outputs.add(hash)
>     return len(all_outputs) == 1
file: `absolute_zero_reasoner/configs/azr_ppo_trainer.yaml`
>     banned_words:
>       - logging
>       - random
>       - multiprocessing
>       - pebble
>       - subprocess
>       - threading
>       - datetime
>       - time
file: `absolute_zero_reasoner/rewards/reward_managers.py`
>                 if not code_validity:
>                     data_dict['code_validity'] = False
>                     data_dict['format_score'] = 0.

### 4. finding: With 0 curated examples, AZR on Qwen2.5-7B-Coder reaches 50.4 total avg (+10.2; code 61.6, math 39.1), above CodeR1-12k (47.4, 10k examples) and AceCoder-RM (47.9, 22k).
file: `README.md`
>       <td>AZR (Ours)</td>
>       <td>Coder</td>
>       <td><b>0</b></td>
>       <td><b>61.6</b> <span style="color:#00AA00">+5.0</span></td>
>       <td>39.1 <span style="color:#00AA00">+15.2</span></td>
>       <td><b>50.4</b> <span style="color:#00AA00">+10.2</span></td>
file: `README.md`
>       <td>CodeR1-12k</td>
>       <td>Ins</td>
>       <td>10k</td>
>       <td>61.3</td>
>       <td>33.5</td>
>       <td>47.4</td>
file: `README.md`
>       <td>AceCoder-RM</td>
>       <td>Ins</td>
>       <td>22k</td>
>       <td>58.3</td>
>       <td>37.4</td>
>       <td>47.9</td>
file: `README.md`
> > **🚧UNDER TESTING🚧** This new merge to `main` is still under testing. Use the `paper` branch to replicate results from original paper. 
limits: seeds and trial counts not stated in the repo; baselines differ in base model (Ins vs Coder); the README says the main branch is under testing and the `paper` branch reproduces the reported results.

### 5. finding: AZR gains grow with model size on Qwen2.5 Coder: total avg +5.7 (3B), +10.2 (7B), +13.2 (14B); Llama3.1-8b gains only +3.2 (16.0 to 19.2).
file: `README.md`
>       <td>Qwen2.5-3B Coder</td>
>       <td>+ AZR (Ours)</td>
>       <td>54.9 <span style="color:#00AA00">+3.7</span></td>
>       <td>26.5 <span style="color:#00AA00">+7.7</span></td>
>       <td>40.7 <span style="color:#00AA00">+5.7</span></td>
file: `README.md`
>       <td>Qwen2.5-7B Coder</td>
>       <td>+ AZR (Ours)</td>
>       <td>61.6 <span style="color:#00AA00">+5.0</span></td>
>       <td>39.1 <span style="color:#00AA00">+15.2</span></td>
>       <td>50.4 <span style="color:#00AA00">+10.2</span></td>
file: `README.md`
>       <td>Qwen2.5-14B Coder</td>
>       <td>+ AZR (Ours)</td>
>       <td>63.6 <span style="color:#00AA00">+3.6</span></td>
>       <td>43.0 <span style="color:#00AA00">+22.8</span></td>
>       <td>53.3 <span style="color:#00AA00">+13.2</span></td>
file: `README.md`
>       <td>Llama3.1-8b</td>
>       <td></td>
>       <td>28.5</td>
>       <td>3.4</td>
>       <td>16.0</td>
file: `README.md`
>       <td>19.2 <span style="color:#00AA00">+3.2</span></td>
limits: seeds and trial counts not stated; four base models only; README notes results are reproduced from the `paper` branch, main branch under testing.
