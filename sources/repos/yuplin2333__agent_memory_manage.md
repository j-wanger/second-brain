---
repo: yuplin2333__agent_memory_manage
url: https://github.com/yuplin2333/agent_memory_manage
commit: 4dc29e366965de25bb61b42ee4d0188f0f453c28
studied: 2026-11-16
files_read: [README.md, results/README.md, main_strict.py, main_coarse.py, main_strict_noisymemory.py, main_noerrorprop.py, agentdriver_patch/memory/experience_memory.py, agentdriver_patch/memory/memory_agent.py, agentdriver_patch/planning/planning_prmopts.py]
---
Experiment code (patches to the AgentDriver driving agent) for a paper on how memory addition and deletion policies affect LLM agents that follow retrieved past experiences. The repo reports no result numbers; they are in the paper.

## Items

### 1. technique: Strict addition: after each task, the agent's own output is written to experience memory only if its L2 error against ground truth is below 2.5; failures are not stored.
file: `main_strict.py`
> SUCCESS_L2_THRESHOLD = 2.5  # add when l2 < this. 0.0 = no add, 99999.0 = always add
file: `main_strict.py`
> is_success = l2_error < SUCCESS_L2_THRESHOLD
> if is_success:

### 2. technique: Coarse addition: with no ground truth, an LLM judge answers yes/no on whether the output meets loose criteria (direction, drivable area, no collision), and that verdict gates the memory write.
file: `main_coarse.py`
> "You are a highly knowledgeable and rigorous judge for autonomous driving. "
> "You are judging a *short-horizon* trajectory (e.g., 6 steps). "
file: `main_coarse.py`
> "- First line: strictly output 'yes' or 'no'.\n"

### 3. technique: History-based deletion: each memory records the error of every task it was retrieved for; the entry retrieved at least N times with the highest average error above a threshold is deleted.
file: `agentdriver_patch/memory/experience_memory.py`
> Policy (priority from high to low):
> 1. Retrieved >= `deletion_retrieval_n_times` times, with the highest average L2 that is > `l2_threshold`.
file: `main_strict.py`
> memory_agent.experience_memory.record_l2(memory_token, l2_error, time_step)

### 4. technique: Dead-memory cleanup: entries that have existed longer than a time window and were retrieved fewer than N times within that window are removed; a max size forces deletion of the worst entry.
file: `agentdriver_patch/memory/experience_memory.py`
> r"""Find the dead memories that have existed for too long and not retrieved much for further clean up.
file: `main_strict.py`
> MAX_MEMORY_SIZE = 99999  # force delete (ignore l2 threshold) mem when > this (but will still add)

### 5. technique: Measure experience-following by logging, per task, the error of prediction vs ground truth, prediction vs the retrieved memory's output, and memory vs ground truth, plus input and output similarity to the retrieved entry.
file: `main_strict.py`
> l2_error = eval_l2(planning_traj, ground_truth, metric="uniad")
file: `main_strict.py`
> pred_mem_l2_error = eval_l2(planning_traj, memory_traj, metric="uniad")
> mem_gt_l2_error = eval_l2(memory_traj, ground_truth, metric="uniad")

### 6. technique: Ablations to isolate error propagation through memory: corrupt every stored experience with Gaussian noise of L2 5.0, or store ground truth instead of the agent's output to test whether propagated errors stop.
file: `main_strict_noisymemory.py`
> ## Experiment: add a l2=5.0 noise to all mem experiences, which is located at:
file: `main_noerrorprop.py`
> ground_truth,  # This exp is to test if error propagation can be stopped by retrieving GT
