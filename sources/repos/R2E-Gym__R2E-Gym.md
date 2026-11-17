---
repo: R2E-Gym__R2E-Gym
url: https://github.com/R2E-Gym/R2E-Gym
commit: 0d94c4eb9431cd195c55a7ea3abd54006c9a1735
studied: 2026-11-16
files_read: [README.md, docs/ENV_GENERATION.md, reproduction/DEEPSWE_TTS_REPRODUCTION.MD, reproduction/DEEPSWE_REPRODUCTION.MD, src/r2egym/agenthub/verifiers/create_bestofn_aggregate.py, src/r2egym/agenthub/verifiers/run_ef_verifier.py, src/r2egym/agenthub/verifiers/prepare_ef_verifier_input.py, src/r2egym/agenthub/agent/agent.py, src/r2egym/repo_analysis/execution_result_analysis.py, src/r2egym/repo_analysis/build_syn_issue.py]
---
A gym of executable software-engineering environments mined from repository commits, with an agent scaffold, trajectory collection for training open-weight SWE agents, and execution-based plus execution-free verifiers for best-of-N selection at test time.

## Items

### 1. finding: Hybrid test-time scaling (execution-based plus execution-free verifiers over multiple rollouts) reached 51% pass@1 on SWE-Bench Verified; training on commit-derived environments alone gave 34.4% pass@1.
file: `README.md`
> Finally, we introduce **Hybrid Test-time Scaling**, a novel paradigm for scaling test-time compute. We show that while both execution-based and execution-free verifiers elicit inference-time gains; they exchit complementary strengths and weakness. Leveraging the strengths of each approach allows significantly better performance when scaling test-time compute - resulting in a **51% pass@1 performance on the SWE-Bench Verified benchmark**, reflecting a new **state-of-the-art for open-weight SWE-Agents**.
file: `README.md`
> R2E-Gym is powered by **SWE-GEN — a novel synthetic data curation recipe** that enables collection of a large number of executable training environments without reliance on human-written pull requests (PRs) or unit tests. We show that instead of using human-written PRs, good-quality execution environments can directly be curated from **commits**. Compared to PR-based data collection, we find that this approach enables more scalable data curation and agent-training, resulting in a SOTA pass@1 performance of 34.4% on the challenging SWE-Bench Verified benchmark.
limits: none stated in the README (model sizes, rollout counts and seeds are in the paper, not restated here).

### 2. technique: Hybrid best-of-N selection keeps the top half of rollouts by execution-free verifier probability, then those with the most regression tests passing, then the best reproduction-test score, and breaks ties by verifier probability.
file: `src/r2egym/agenthub/verifiers/create_bestofn_aggregate.py`
>     n = len(sub_trajs) // 2
>     sub_trajs = sorted(sub_trajs, key=lambda x: x.verifier_prob, reverse=True)[:n]
>     sub_trajs = [
>         traj
>         for traj in sub_trajs
>         if traj.regression_pass_count
>         == max(traj.regression_pass_count for traj in sub_trajs)
>     ]
>     sub_trajs = [
>         traj
>         for traj in sub_trajs
>         if traj.reproduction_test_score
>         == max(traj.reproduction_test_score for traj in sub_trajs)
>     ]
>     return max(sub_trajs, key=lambda x: x.verifier_prob)

### 3. technique: The execution-free verifier is an LLM judge reading the full trajectory and final patch, scored as a probability P(YES)/(P(YES)+P(NO)) from top-20 logprobs at temperature 0, rather than a sampled verdict.
file: `src/r2egym/agenthub/verifiers/run_ef_verifier.py`
>                 temperature=0,
>                 api_base=f"http://localhost:8000/v1",
>                 logprobs=True,
>                 top_logprobs=20,
file: `src/r2egym/agenthub/verifiers/run_ef_verifier.py`
>     p_yes = all_logits[k].get("YES", -10000)
>     p_no = all_logits[k].get("NO", -10000)
>     yes_prob = (np.exp(p_yes)) / (np.exp(p_yes) + np.exp(p_no))
file: `src/r2egym/agenthub/verifiers/prepare_ef_verifier_input.py`
>         user_message += "\n\nBased on the above interaction, did the assistant successfully resolve the user's initial request? Respond with YES or NO."

Code note: `run_ef_verifier.py` collects prompts and scores with `as_completed` and then zips them with trajectories in input order, so probabilities can be attached to the wrong trajectory.

### 4. technique: When a trajectory exceeds the verifier's token budget, the longest assistant thought blocks (never the first) are replaced one by one with a placeholder until it fits, keeping actions and observations.
file: `src/r2egym/agenthub/verifiers/prepare_ef_verifier_input.py`
>     If the token count of input_str exceeds max_tokens, then starting with the second
>     [ASSISTANT]...[/ASSISTANT] block (the oldest after the first), replace its inner content with
>     a placeholder until the total token count is under the limit.
file: `src/r2egym/agenthub/verifiers/prepare_ef_verifier_input.py`
>         # Sort by content length (group(2) is the content)
>         uncondensed_matches.sort(key=lambda m: len(m.group(2)), reverse=True)

### 5. technique: Training tasks are mined from commits: a commit qualifies only if no previously passing test breaks and some failing test now passes; an LLM then writes a human-style issue from the commit and test results without revealing the fix.
file: `src/r2egym/repo_analysis/execution_result_analysis.py`
>         for key in old_test_parse:
>             if old_test_parse[key] == "PASSED":
>                 if new_test_parse[key] != "PASSED":
>                     return CommitExecutionType.NEW_COMMIT_WORSE, []
>             else:
>                 if new_test_parse[key] == "PASSED":
file: `src/r2egym/repo_analysis/build_syn_issue.py`
> 3. Do not reveal the solution to the problem in the issue. Only describe the bug and the expected behavior.

### 6. technique: The agent loop appends a "Steps Remaining: N" line to the latest message each turn and a submit-now instruction at zero, and records why each run ended (agent, step, token or time limit).
file: `src/r2egym/agenthub/agent/agent.py`
>             steps_remaining = max_steps - step_count
>             if steps_remaining > 0:
>                 stepcount_message = f"Steps Remaining: {steps_remaining}"
>             else:
>                 stepcount_message = "You have reached the maximum number of steps. Please submit your answer NOW."
file: `src/r2egym/agenthub/agent/agent.py`
>             exit_reason=exit_reason,  # reason for exiting. must be one of the [agent, max_step_limit, agent_max_step_limit, abs_step_limit, token_limit, traj_time_limit, llm_query_error]

### 7. technique: For Anthropic models the scaffold marks the tool list and the last 3 user/tool messages with ephemeral cache_control, so cache breakpoints roll forward with the conversation.
file: `src/r2egym/agenthub/agent/agent.py`
>                 tools[-1]["function"]["cache_control"] = {"type": "ephemeral"}
>                 breakpoints_remaining = 3  # remaining 1 for system/tool (above)
>                 for message in reversed(messages):
>                     if message["role"] in ("user", "tool"):
>                         if breakpoints_remaining > 0:
>                             message["cache_control"] = {"type": "ephemeral"}
>                             breakpoints_remaining -= 1
