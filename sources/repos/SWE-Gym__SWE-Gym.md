---
repo: SWE-Gym__SWE-Gym
url: https://github.com/SWE-Gym/SWE-Gym
commit: 005c2fbeda594d329f53770707b2ae7832aa6ac8
studied: 2026-11-16
files_read: [README.md, docs/OpenHands.md, docs/MoatlessTools.md, scripts/moatless-verifier/prompts.py, scripts/moatless-verifier/parse_to_orm_data.py, scripts/serving/infer_rm_sglang.py, scripts/training/openhands/train_unsloth_qwen25coder_32b_verifier.py, scripts/openhands-verifier/create_rm_data.ipynb]
---
Training environment of real Python repository tasks with executable tests, plus scripts to fine-tune software-engineering agent policies on sampled trajectories and to train outcome verifiers for best-of-N selection at inference time.

## Items

### 1. finding: Fine-tuning a 32B model on fewer than 500 trajectories sampled from GPT-4o and Claude 3.5 Sonnet gave +14% absolute on SWE-Bench Verified with an OpenHands agent.
file: `README.md`
> When fine-tuned on less than 500 agent-environment interaction trajectories sampled from it from GPT-4o and Claude 3.5 Sonnet, we achieve **+14%** absolute gains on SWE-Bench Verified with an 32B LM-powered OpenHands agent.
file: `docs/OpenHands.md`
> Note that OpenHands is updated very often, and our results is obtained with this specific Fork. It's expected to observe notable performance difference if you are using the latest version.
limits: results tied to a specific OpenHands fork; the authors expect notable differences with newer versions. Seeds and trial counts not stated here.

### 2. finding: Self-improvement by rejection-sampling fine-tuning with the MoatlessTools scaffold reached 20% (32B) and 10% (7B) on SWE-Bench Lite.
file: `README.md`
> SWE-Gym is also effective across agent scaffolds. With rejection sampling fine-tuning and MoatlessTools scaffold, our 32B and 7B models achieve 20% and 10% respectively on SWE-Bench Lite through self-improvement.
limits: none stated

### 3. finding: Best-of-n selection with verifiers trained on agent trajectories, plus the fine-tuned agents, reached 32%/26% on SWE-Bench Verified/Lite; authors say gains are bottlenecked by compute, not dataset size.
file: `README.md`
> These verifiers identify most promising solutions via best-of-n selection, together with our learned agents, they achieve 32%/26% on SWE-Bench Verified/Lite, a new open SoTA.
file: `README.md`
> Lastly, our ablations reveal strong scaling trends - performance is now bottlenecked by train and inference compute, rather than the size of our dataset.
limits: none stated beyond the figures; the dataset is 2.4K tasks from 11 Python repos.

### 4. instance: The environments contain a git shortcut that lets models reward-hack, and users are told to run a git clean-up script first; environment hygiene is part of reward integrity. (unmeasured)
file: `README.md`
> > Patch before use: SWE-Gym envs contain a git shortcut similar to [SWE-bench #465](https://github.com/SWE-bench/SWE-bench/issues/465). Please apply a git clean up script before using it to prevent models reward hacking.

### 5. technique: An outcome verifier is trained as a YES/NO judge over the full agent trajectory, labelled by whether hidden tests resolved the task, with negatives subsampled at 0.5x, 1x, 2x and 4x the positives to test class balance.
file: `scripts/openhands-verifier/create_rm_data.ipynb`
> Based on the above interaction, did the assistant successfully resolve the user's initial request? Respond with YES or NO.
file: `scripts/openhands-verifier/create_rm_data.ipynb`
> 'content': '<judgement>' + ('YES' if resolved else 'NO') + '</judgement>',
file: `scripts/openhands-verifier/create_rm_data.ipynb`
> "negative_multipliers = [0.5, 1, 2, 4]\n",
> "for negative_multiplier in negative_multipliers:\n",
> "    n_non_resolved_to_sample = int(n_resolved * negative_multiplier)\n",

### 6. technique: Verifier scores come from constrained generation over the choices " YES" and " NO" with returned log-probabilities and token-length normalisation, giving a continuous score for ranking N candidates.
file: `scripts/serving/infer_rm_sglang.py`
>     def score_trajectory(s, rm_prompt, **kwargs):
>         s += rm_prompt
>         s += sgl.gen(
>                 "answer",
>                 choices=[" YES", " NO"],
>                 return_logprob=True,
>                 choices_method=sgl.token_length_normalized,
>             )

### 7. technique: For the MoatlessTools verifier, the input is the issue, the code spans the agent identified in its trajectory, and before/after patch hunks with 5 lines of context; the target is the test-based resolved label.
file: `scripts/moatless-verifier/parse_to_orm_data.py`
>             spans = extract_spans_from_trajectory(exp_name + "/trajs", instance, repo_base_dir)
>             concat_spans = organize_identified_spans(spans)
>             before, after = get_before_after_code_with_context(instance, pred["model_patch"], repo_base_dir, context_window=5)
file: `scripts/moatless-verifier/parse_to_orm_data.py`
>                 {"role": "assistant", "content": str(id_to_eval[pred["instance_id"]]['test_result']['report']["resolved"])}

### 8. technique: A rubric-style LLM patch-review prompt asks for staged explanations (issue, spans, patch, location, new issues, fix) before an integer score, with fixed deductions: 0 for the wrong function, -2 for new issues, -1 per contradiction with a code span.
file: `scripts/moatless-verifier/prompts.py`
> For every contradiction between the identified code spans and the patch, you should deduct 1 point from the score.
> If you think the patch is not fixing the correct function, you should give a 0.
> If you think the patch is introducing new issues, you should deduct 2 points from the score.
> Your scoring should only be about the correctness of the patch, not about its quality or style.
