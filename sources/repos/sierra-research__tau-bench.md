---
repo: sierra-research__tau-bench
url: https://github.com/sierra-research/tau-bench
commit: 59a200c6d575d595120f1cb70fea53cef0632f6b
studied: 2026-11-16
files_read: [README.md, tau_bench/run.py, tau_bench/envs/base.py, tau_bench/envs/user.py, tau_bench/agents/tool_calling_agent.py, tau_bench/envs/retail/tools/think.py, tau_bench/envs/retail/wiki.md, tau_bench/envs/retail/rules.py, auto_error_identification.py]
---
A benchmark for customer-service tool agents (airline and retail domains) where an LLM-simulated user talks to the agent, the agent follows a written policy and calls domain tools against a mock database, and success is judged by the final database state; the README marks these tasks as outdated in favour of tau2/tau3-bench.

## Items

### 1. technique: reward is binary by state comparison: hash the final database, reload a fresh copy, replay the gold actions, and compare hashes; any required output strings must also appear in the agent's replies
file: `tau_bench/envs/base.py`
>         # Check if the database changes are correct. If they are not correct, then we set the reward to 0.
>         # TODO: cache gt_data_hash in tasks.py (low priority)
>         self.data = self.data_load_func()
>         for action in self.task.actions:
>             if action.name not in self.terminate_tools:
>                 self.step(action)
>         gt_data_hash = self.get_data_hash()
>         info = RewardActionInfo(
>             r_actions=data_hash == gt_data_hash, gt_data_hash=gt_data_hash
>         )
file: `tau_bench/envs/base.py`
>                     if (
>                         action.name == RESPOND_ACTION_NAME
>                         and output.lower()
>                         in action.kwargs["content"].lower().replace(",", "")
>                     ):

### 2. technique: pass^k (probability all k trials of a task succeed) is computed per task as C(c,k)/C(n,k) from c successes in n trials, then averaged over tasks, to measure consistency rather than best-of-k
file: `tau_bench/run.py`
>     pass_hat_ks: dict[int, float] = {}
>     for k in range(1, num_trials + 1):
>         sum_task_pass_hat_k = 0
>         for c in c_per_task_id.values():
>             sum_task_pass_hat_k += comb(c, k) / comb(num_trials, k)
>         pass_hat_ks[k] = sum_task_pass_hat_k / len(c_per_task_id)

### 3. finding: reliability across repeated trials drops well below single-trial success: best tool-calling agent goes from pass^1 0.460 to pass^4 0.225 (airline) and 0.692 to 0.462 (retail); ReAct and Act with gpt-4o score below plain tool-calling on airline
file: `README.md`
> | [TC (claude-3-5-sonnet-20241022)](https://www.anthropic.com/news/3-5-models-and-computer-use)      | **0.460**     | **0.326**     | **0.263**     | **0.225**     |
> | [TC (gpt-4o)](https://platform.openai.com/docs/guides/function-calling)     | 0.420     | 0.273     | 0.220     | 0.200     |
file: `README.md`
> | [Act](https://arxiv.org/abs/2210.03629) (gpt-4o)     | 0.365 | 0.217 | 0.160 | 0.140     |
> | [ReAct](https://arxiv.org/abs/2210.03629) (gpt-4o)     | 0.325 | 0.233 | 0.185 | 0.160     |
file: `README.md`
> | [TC (claude-3-5-sonnet-20241022)](https://www.anthropic.com/news/3-5-models-and-computer-use)      | **0.692**     | **0.576**     | **0.509**     | **0.462**     |
file: `README.md`
> **⚠️ WARNING: The tasks in this repo are not updated.** This repository contains outdated versions of the airline and retail tasks. Please use [τ³-bench](https://github.com/sierra-research/tau2-bench) for the latest fixed tasks and new domains.
limits: README states the tasks are outdated and later fixed in tau3-bench; trial count, task count and user-simulator model for the leaderboard rows are not stated in the README (default user simulator is gpt-4o); several retail rows are "??".

### 4. technique: the simulated user gets the hidden task instruction plus rules to reveal it one step at a time, never invent missing facts, and emit ###STOP### when done; the "verify" variant regenerates the user turn up to 3 times until an LLM supervisor accepts it
file: `tau_bench/envs/user.py`
> - Just generate one line at a time to simulate the user's message.
> - Do not give away all the instruction at once. Only provide the information that is necessary for the current step.
> - Do not hallucinate information that is not provided in the instruction. For example, if the agent asks for the order id but it is not mentioned in the instruction, do not make up an order id, just say you do not remember or have it.
> - If the instruction goal is satisified, generate '###STOP###' as a standalone message without anything else to end the conversation.
file: `tau_bench/envs/user.py`
> class VerifyUserSimulationEnv(LLMUserSimulationEnv):
>     def __init__(self, model: str, provider: str, max_attempts: int = 3) -> None:

### 5. technique: a no-op "think" tool gives the agent a place to reason or keep scratch notes in the log without touching state
file: `tau_bench/envs/retail/tools/think.py`
>                     "Use the tool to think about something. It will not obtain new information or change the database, "
>                     "but just append the thought to the log. Use it when complex reasoning or some cache memory is needed."

### 6. technique: the domain policy document is the agent's entire system prompt, and the policy rule "at most one tool call at a time" is enforced in the loop by keeping only the first tool call of each assistant message
file: `tau_bench/agents/tool_calling_agent.py`
>         messages: List[Dict[str, Any]] = [
>             {"role": "system", "content": self.wiki},
>             {"role": "user", "content": obs},
>         ]
file: `tau_bench/agents/tool_calling_agent.py`
>             if action.name != RESPOND_ACTION_NAME:
>                 next_message["tool_calls"] = next_message["tool_calls"][:1]
file: `tau_bench/envs/retail/wiki.md`
> - Before taking consequential actions that update the database (cancel, modify, return, exchange), you have to list the action detail and obtain explicit user confirmation (yes) to proceed.
file: `tau_bench/envs/retail/wiki.md`
> - You should at most make one tool call at a time, and if you take a tool call, you should not respond to the user at the same time. If you respond to the user, you should not make a tool call.

### 7. technique: failed trajectories are triaged by an LLM classifier that first assigns fault to user, agent or environment against the gold actions, then labels the fault type; the code omits the trajectory from the prompt when a task grades on outputs
file: `auto_error_identification.py`
>             instruction=f"{ctx_desc}\n\nDetermine the entity that is responsible for the fault. The user is responsible for the fault if they caused an action that was not grounded in the user instruction. The agent is responsible for the fault if they took an action that was not correct (or took the action with the wrong arguments). The environment is responsible for all other faults.",
>             text=context,
>             options=["The user", "The agent", "The environment (neither user nor agent)"],
file: `auto_error_identification.py`
>     if len(ground_truth_outputs) > 0:
>         context += f"""
> 
> ----- start required outputs -----
> {ground_truth_outputs}
> ----- end required outputs -----"""
>     else:
file: `README.md`
> Please note that this feature utilizes an LLM, which may lead to inaccurate error identifications.
