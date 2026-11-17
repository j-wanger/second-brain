---
repo: OpenHands__codescout
url: https://github.com/OpenHands/codescout
commit: f25decf9f7edde4fd7f4427e71a05c18aaf27eba
studied: 2026-11-16
files_read: [README.md, AGENTS.md, README_Training.md, src/rewards/README.md, src/rewards/multiturn.py, src/rewards/file_localization/file_localization.py, src/rewards/file_localization/module_rewards.py, src/tools/localization_finish.py, src/generator/code_search_generator.py, src/prompts/templates/system_prompt_custom_finish.j2, src/prompts/templates/file_module_custom_finish.j2, configs/reward_config_4b.yaml, configs/reward_config_1.7b.yaml, configs/reward_config_14b.yaml]
---
Training code for CodeScout, small models (1.7B, 4B, 14B) trained with reinforcement learning to localize the files, classes and functions an issue touches, using only a Unix terminal plus a structured finish tool.

## Items

### 1. idea: A code-search agent given only a plain Unix terminal can, with a good RL recipe, match or beat agents equipped with specialized tools such as repository graphs.
file: `README.md`
> Most prior methods on agentic code search equip the agent with complex, specialized tools, such as repository graphs derived from static analysis. In [our paper](https://arxiv.org/abs/2603.17829), we demonstrate that, with an effective reinforcement learning recipe, a coding agent equipped with *nothing more* than a standard Unix terminal can be trained to achieve strong results.

### 2. finding: On SWE-Bench Verified, Pro and Lite localization, CodeScout models are reported superior or competitive versus 2-18x larger base and post-trained LLMs, sometimes approaching Claude Sonnet.
file: `README.md`
> Our experiments on three benchmarks (SWE-Bench Verified, Pro, and Lite) reveal that our models consistently achieve superior or competitive performance over **2-18×** larger base and post-trained LLMs and sometimes approach performance provided by closed models like Claude Sonnet, even when using specialized scaffolds.
limits: none stated in the repo; numbers are in the paper, not here; the README headline elsewhere says "8-18x larger", inconsistent with "2-18×"

### 3. technique: The RL reward is the unweighted sum of file-level, module-level and entity-level F1 between the locations submitted through the finish tool and those parsed from the gold patch.
file: `src/rewards/file_localization/file_localization.py`
>     reward = (
>         file_f1_score * file_level_weight
>     + module_f1_score * module_level_weight
>     + entity_f1_score * entity_level_weight
>     )
file: `README.md`
> We train 1.7B, 4B, and 14B models using RL wherein our reward function is the sum of file-level, module-level, and function-level F1 scores. 

### 4. technique: Answers are submitted through a typed finish tool (file, optional class, optional function) that ends the conversation; rollouts that never call it get zero reward.
file: `src/tools/localization_finish.py`
>             loc_dict = locations_to_dict_list(action.locations)
>             text = json.dumps(loc_dict, indent=2)
>             conversation.state.execution_status = ConversationExecutionStatus.FINISHED
file: `src/generator/code_search_generator.py`
>     # NOTE: Hard-coded final message to ensure all rollouts that don't call the custom finish tool have reward == 0

### 5. technique: The final turn must contain exactly one tool call and no trailing text, checked on the decoded tokens; otherwise the structured answer is discarded and reward is zero.
file: `src/generator/code_search_generator.py`
>         # First sanity check -- verify if there is exactly one <tool_call> and one </tool_call> in response (if there are multiple tool calls give 0 reward regardless of correctness)
file: `src/generator/code_search_generator.py`
>         # NOTE: The agent called the custom finish tool but there were some sanity check issues like calling the tool multiple times, having extra text after ending the tool-call, calling this tool in parallel with other tools etc. Give 0 reward in such cases.

### 6. technique: Rollouts that exhaust the turn limit without calling the finish tool have their loss masked out entirely, rather than being trained on as zero-reward samples.
file: `src/generator/code_search_generator.py`
>                 # mask loss completely from trajectories that exhausted all steps without calling the custom finish tool
>                 if trajectory_exhausted_steps:
>                     logger.info("Trajectory exhausted all steps without calling the custom finish tool. Masking out loss from this rollout.")
>                     for i in range(len(mask)):
>                         mask[i] = 0

### 7. technique: The largest model's reward config adds a turn-count reward of 1.0 only when the trajectory uses exactly 4 turns (min and max both 4), shaping episode length alongside the F1 reward.
file: `configs/reward_config_14b.yaml`
>   - fn: multiturn_reward
>     args:
>       maximal_turns: 4
>       minimal_turns: 4
file: `src/rewards/multiturn.py`
>     if (num_turns >= minimal_turns) and (num_turns <= maximal_turns):
>         return 1.0

### 8. instance: The search system prompt manages context by forbidding whole-file reads: check size with wc -l, read in 100-line chunks, cap at 5 parallel bash calls and 4 turns (unmeasured).
file: `src/prompts/templates/system_prompt_custom_finish.j2`
> ### Reading Files (CRITICAL for context management)
> - NEVER read entire large files with `cat` - this will blow up your context window
> - ALWAYS check file size first: `wc -l path/to/file.py`
> - For files > 100 lines, read in chunks:
file: `src/prompts/templates/system_prompt_custom_finish.j2`
> - You have up to 4 turns to explore and return your answer
file: `src/prompts/templates/system_prompt_custom_finish.j2`
> - NEVER exceed 5 parallel bash tool calls in a single turn
