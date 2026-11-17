---
repo: ag2ai__Agents_Failure_Attribution
url: https://github.com/ag2ai/Agents_Failure_Attribution
commit: 1bcbbd96ba563400cededae6189833b8ea59dcae
studied: 2026-11-16
files_read: [README.md, awesome-failure-attributions/README.md, Automated_FA/Lib/utils.py, Automated_FA/inference.py, Automated_FA/evaluate.py, Who&When/Hand-Crafted/1.json]
---
Code and data for the Who&When benchmark (ICML 2025): given a failed multi-agent trajectory, an LLM judge must name the agent responsible and the step of the decisive error. The headline result tables are only images and the paper PDF, so no measured numbers are quotable from text files here.

## Items

### 1. instance: Failure attribution is framed as a labelled task: for each failed multi-agent trace, annotate the responsible agent, the decisive error step, and a natural-language reason; 184 tasks. (unmeasured)
file: `README.md`
> - **184** annotated failure tasks collected from
file: `README.md`
> - **Fine-grained annotations** for each failure, including:
>   - The failure-responsible agent (who failed),
>   - The decisive error step (when the critical error occurred),
>   - A natural language explanation of the failure.

### 2. technique: Three LLM-judge protocols for locating the decisive error: all-at-once (whole log in one prompt), step-by-step (incremental history, one Yes/No verdict per step, stop at first Yes), and binary search over halves of the log.
file: `Automated_FA/Lib/utils.py`
> def all_at_once(client: AzureOpenAI, directory_path: str, is_handcrafted: bool, model: str, max_tokens: int):
>     """
>     Analyzes chat history by feeding the entire conversation at once to the model.
>     """
file: `Automated_FA/Lib/utils.py`
> def step_by_step(client: AzureOpenAI, directory_path: str, is_handcrafted: bool, model: str, max_tokens: int):
>     """
>     Analyzes chat history step by step, asking the model at each step if an error occurred.
>     """
file: `Automated_FA/Lib/utils.py`
>             if answer.lower().strip().startswith("1. yes"):
file: `Automated_FA/Lib/utils.py`
>                 break # Stop processing this file once an error is found

### 3. technique: The step-by-step judge is explicitly told not to be overly critical and to flag only errors that clearly derail the process, since it stops at the first step it flags.
file: `Automated_FA/Lib/utils.py`
>                 "Please respond with 'Yes' or 'No' and provide a clear explanation for your judgment. "
>                 "Note: Please avoid being overly critical in your evaluation. Focus on errors that clearly derail the process."

### 4. technique: Binary-search attribution asks the judge which half of a log segment holds the most critical error and recurses; when the reply names neither half, it picks a half at random.
file: `Automated_FA/Lib/utils.py`
>         f"Based on your analysis, predict whether the most critical error is more likely to be located in the upper half ({upper_half_desc}) or the lower half ({lower_half_desc}) of this segment.\n"
file: `Automated_FA/Lib/utils.py`
>         print(f"Warning: Ambiguous response '{result}' from LLM for segment {start}-{end}. Randomly choosing a half.")
>         if random.randint(0, 1) == 0:

### 5. instance: All three judge prompts include the task's ground-truth answer, which a deployed debugger would not have; the code itself flags this as removable. (unmeasured)
file: `Automated_FA/Lib/utils.py`
>             f"The Answer for the problem is: {ground_truth}\n" # Included as per original code - remove if ground truth shouldn't be used in prompt

### 6. technique: Scoring is exact string match on agent name and step number, with accuracy divided by all labelled files, so traces whose prediction failed to parse count as wrong.
file: `Automated_FA/evaluate.py`
>                 if actual_agent == pred['predicted_agent']:
>                     correct_agent += 1
>                 if actual_step == pred['predicted_step']:
>                     correct_step += 1
file: `Automated_FA/evaluate.py`
>     agent_accuracy = (correct_agent / total_files) * 100 if total_files > 0 else 0.0
