---
repo: BillHuang2001__evogit
url: https://github.com/BillHuang2001/evogit
commit: 545028cdcfaf4c5b6616d528b3e5d26f992a883c
studied: 2026-11-16
files_read: [README.md, design_doc/readme.md, experiments/evogit_web_prompt.py, experiments/evogit_llm_prompt.py, experiments/evogit_web_main.py, experiments/evogit_algorithm.py, evox_extension.py, python-impl/evogit/api.py, python-impl/evogit/utils/prompt.py, python-impl/evogit/bubblewrap_run.sh]
---
A population of LLM coding agents evolves a shared codebase as an evolutionary algorithm whose individuals are git commits: mutation is an LLM edit, crossover is a git merge, selection is an LLM judge over diffs, and a human steers by editing a staged design document.

## Items

### 1. technique: Constrained mutation: the agent edits only a random 64-128 line span of one random file, marked with <|EDIT|> tags and shown with 200 lines of surrounding context plus that commit's linter output.
file: `python-impl/evogit/api.py`
> def _generate_random_section(n_lines: int) -> Tuple[int, int]:
>     """Generate a random section of the code, 64 - 128 lines long"""
>     random_length = random.randint(64, 128)
file: `python-impl/evogit/api.py`
>         # takes 200 lines before this section and 200 lines after this section
file: `experiments/evogit_web_prompt.py`
> The **immediate assignment** is to make an improvement to the provided section of code that contributes to the task.
> The editable section is marked with <|EDIT|> and <|END_EDIT|>.

### 2. technique: Selection by LLM judge on the diff: the model sees the diff plus linter/compiler output before and after and answers only "good" or "bad"; an unparseable answer counts as bad and the offspring replaces the parent only if good.
file: `experiments/evogit_web_prompt.py`
> If after this change, the code is relatively better, please respond with "good", otherwise, please respond with "bad".
file: `python-impl/evogit/api.py`
>             logger.warning(
>                 f"Unknown response from LLM: {response}. Assuming the change is bad."
>             )
>             result[idx] = False

### 3. technique: Crossover is a git merge of two agents' commits with each conflict hunk resolved by a random ours/theirs choice; the merge commit survives only if the judge rates it better than both parents.
file: `python-impl/evogit/api.py`
>         for file in conflicted_files:
>             count = git.count_conflicts(config, file)
>             strategy = random.choices(
>                 [True, False],
>                 weights=[config.accept_ours_prob, 1 - config.accept_ours_prob],
file: `experiments/evogit_algorithm.py`
>             # a merge commit is better if it is better than both parents

### 4. technique: Evaluation results are stored as git notes on each commit and reused instead of re-running; notes and branches are pushed and fetched so agents on other hosts coordinate only through the shared repository, with no message passing.
file: `python-impl/evogit/api.py`
>         # try to read the result from the git notes
>         # if the result is found, directly return the result without evaluating
file: `README.md`
> * 🧠 **Decentralized Coordination**: Agents operate independently and coordinate organically through the shared version graph. This resembles stigmergy in biological systems, where interactions are indirect and mediated by the environment.

### 5. technique: Sparse human oversight: every 10 iterations the run pauses, the task prompt switches to the next human-edited design-doc stage, and the human may pick one commit to replace the whole population.
file: `experiments/evogit_web_main.py`
>         if (i + 1) % human_feedback_every == 0:
>             STAGE += 1
file: `experiments/evogit_web_main.py`
>                 workflow.algorithm.pop = torch.broadcast_to(commit_id_arr, workflow.algorithm.pop.shape)
file: `design_doc/readme.md`
> In task 1, human is allow to feedback every 10 iterations, therefore having 12 stages in total.

### 6. technique: Generated programs can be run under bubblewrap with all namespaces unshared, read-only system binds and a tmpfs /tmp; the web experiment config leaves it off (enable_sandbox=False).
file: `python-impl/evogit/bubblewrap_run.sh`
>     --tmpfs /tmp \
>     --die-with-parent \
>     --unshare-all \
file: `experiments/evogit_web_main.py`
>     enable_sandbox=False,
