---
repo: allenai__SERA
url: https://github.com/allenai/SERA
commit: 1ca8673bd527b164dc9eb89841c96416ec8ce1a7
studied: 2026-11-16
files_read: [README.md, sera/main.py, sera/config_schema.py, sera/configs/pipeline/default_pipeline.yaml, sera/datagen/data/eval/eval.py, sera/datagen/data/distill/distill.py, sera/datagen/data/create_rollout_one_prompts.py, sera/datagen/data/filter.py, sera/datagen/data/postprocess/postprocess.py, sera/datagen/data/generate/generate.py, sera/datagen/train/README.md, dualpipev_nopack_findings.md, loss_gap_code_analysis.md]
---
SERA (Soft-Verified Efficient Repository Agents) is a pipeline that generates SWE-agent coding trajectories from any repository with a teacher model and filters them for fine-tuning small coding agents, without needing real bugs or tests. The SWE-agent and mini-swe-agent submodules are empty in this clone, so the synthetic-PR step itself was not read.

## Items

### 1. technique: Test-free trajectory generation in two rollouts: rollout one gets a vague bug prompt about a function sampled from the codebase; its fix steps are rewritten into a realistic synthetic PR issue; rollout two solves that issue from scratch.
file: `sera/configs/pipeline/default_pipeline.yaml`
> <fix_steps> describes a sequence of edits applied to solve a bug. An example PR issue of a different bug is shown in <demonstration_issue>.
>   Your task is to create a realistic PR that follows the format of the example PR in <demonstration_issue>.
file: `sera/configs/pipeline/default_pipeline.yaml`
> "Possible bug in the library related to {{start_fn}} in {{start_fn_file}}.\nWhen I call {{start_fn}}() my behavior is not what is expected. The issue may be in {{start_fn}} or a function downstream/upstream of it.",
file: `sera/datagen/data/distill/distill.py`
> if synth_metadata["is_good_patch"] and synth_metadata["synth_pr"]:
>                     inst["problem_statement"] = synth_metadata["synth_pr"]

### 2. technique: Soft verification replaces unit tests: a rollout-two trajectory is kept when its patch recalls at least a threshold fraction of rollout one's non-blank changed lines (1 = exact match, 0 = no verification).
file: `sera/datagen/data/eval/eval.py`
> # Calculate recall
>     match_count = 0
>     for line in target_patch_changes:
>         if line in produced_patch_changes:
>             match_count += 1
>             produced_patch_changes.remove(line)
>     if len(target_patch_changes) == 0:
>         return None
>     return (match_count / len(target_patch_changes)) >= threshold
file: `sera/config_schema.py`
> # Soft verification threshold. 1 for hard-verify. 1 > r > 0 for soft-verify. 0 for no verify.

### 3. technique: An LLM judge checks that each rollout-one fix actually addresses its initial prompt; trajectories judged bad, or that did not end in a submit, are dropped from training data.
file: `sera/configs/pipeline/default_pipeline.yaml`
> <fix_steps> describes the steps an AI agent took to fix a bug described by <initial_prompt>.
>   Your task is to judge if the final fix is a valid fix aligning with <initial_prompt>.
>   Write your final answer as a yes or no in <output> tags.
file: `sera/datagen/data/postprocess/postprocess.py`
> if enforce_submit and exit_status.lower() != "submitted":
>             return None

### 4. technique: Trajectory-quality filters for agent SFT data: drop trajectories whose patch changes more than 40 lines, or whose average tool-response length exceeds 600 tokens.
file: `sera/datagen/data/filter.py`
> PATCH_EDIT_MAX = 40
> TOOL_CALL_TOKEN_MAX = 600
file: `sera/datagen/data/filter.py`
> # Mark trajectories with average tool call response > TOOL_CALL_TOKEN_MAX for removal

### 5. finding: Fine-tuning on a 48000-trajectory subset of GLM 4.6 trajectories gives 51.7% on SWE-Bench Verified at 32K context for a 32B model, reported as state of the art for that size.
file: `README.md`
> - 48000 sample dataset of GLM 4.6 trajectories that result in SoTA 51.7% on SWE-Bench Verified at 32K context for 32B models.
limits: none stated in the repo (details deferred to the technical report)

### 6. instance: Agent SFT data must carry the agent's real system prompt including tool definitions, and loss only on assistant turns; the repo adds both in postprocessing because the trainer does neither. (unmeasured)
file: `sera/datagen/train/README.md`
> - Making sure that the correct system prompt is added into the training data. axolotl does _not_ automatically apply chat templates, so we manually add the system prompt including the tools when we postprocess our data.
> - Making sure that the model only trains on assistant turns (which we control using a train key we add in postprocessing)
