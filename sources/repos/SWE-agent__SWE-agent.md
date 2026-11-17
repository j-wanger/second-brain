---
repo: SWE-agent__SWE-agent
url: https://github.com/SWE-agent/SWE-agent
commit: 3ea751c087f32b16e039a2233dd6eefecef325d5
studied: 2026-11-16
files_read: [README.md, docs/background/aci.md, docs/background/architecture.md, config/default.yaml, config/sweagent_0_7/07.yaml, sweagent/agent/history_processors.py, sweagent/agent/action_sampler.py, sweagent/agent/reviewer.py, sweagent/agent/agents.py, sweagent/tools/tools.py, tools/windowed_edit_linting/bin/edit, tools/review_on_submit_m/README.md, tools/review_on_submit_m/bin/submit, tools/search/bin/search_dir, tools/filemap/bin/filemap]
---
A configurable software-engineering agent built around the idea of an Agent-Computer Interface (ACI): custom tools, history processors, action samplers and retry/review loops, all set in YAML, running in containers via SWE-ReX.

## Items

### 1. idea: The agent-computer interface (tool set and interaction format) deserves design effort like prompts do; a well-designed ACI beats a baseline agent without one.
file: `docs/background/aci.md`
> Just like how typical language models requires good prompt engineering, **good ACI design leads to much better results when using agents**. As we show in the SWE-agent [paper](https://arxiv.org/abs/2405.15793), a baseline agent without a well-tuned ACI does much worse than SWE-agent.

### 2. instance: Tool outputs shaped for the model: a file viewer showing 100 lines per turn, a search listing only matching files (more context confused the model), and an explicit message for empty output. (unmeasured)
file: `docs/background/aci.md`
> 2. We supply the agent with a **special-built file viewer**, instead of having it just `cat` files. We found that this file viewer works best when displaying just 100 lines in each turn. The **file editor** that we built has commands for scrolling up and down and for performing a search within the file.
> 3. We supply the agent with a special-built full-directory string **searching command**. We found that it was important for this tool to succinctly list the matches- we simply list each file that had at least one match. Showing the model more context about each match proved to be too confusing for the model.
> 4. When commands have an empty output we return a message saying "Your command ran successfully and did not produce any output."

### 3. technique: The edit tool lints before and after an edit; if the edit adds new flake8 errors it is reverted and the model sees the errors, the would-be result and the original, plus "do not re-run the same failed edit".
file: `tools/windowed_edit_linting/bin/edit`
>     if new_flake8_output:
>         # Show error and revert changes
>         with_edits = wf.get_window_text(line_numbers=True, status_line=True, pre_post_line=True)
>         wf.undo_edit()
file: `tools/windowed_edit_linting/bin/edit`
> Your changes have NOT been applied. Please fix your edit command and try again.
> DO NOT re-run the same failed edit command. Running it again will lead to the same error."""

### 4. technique: Directory search returns only file names with match counts, and refuses with "Please narrow your search" when more than 100 files match.
file: `tools/search/bin/search_dir`
>     # if num_files is > 100, print an error
>     if [ $num_files -gt 100 ]; then
>         echo "More than $num_files files matched for \"$search_term\" in $dir. Please narrow your search."

### 5. technique: History processor keeps only the last n observations (5 in the original paper config), replacing older ones with a line count; tags can force keep/remove, and a polling interval limits how often the prefix changes so prompt caching survives.
file: `sweagent/agent/history_processors.py`
>     This is our most classic history processor, used in the original paper
>     to elide but the last 5 observations.
>     Elided observations are replaced by "Old environment output: (n lines omitted)".
file: `sweagent/agent/history_processors.py`
>     Note that using this history processor will break prompt caching (as the
>     history of every query will change every time due to the elided observations).
>     There are some workarounds possible with the `polling` parameter.
>
>     However, most SotA models can now fit a lot of context, so generally this
>     history processor is not always needed anymore.
file: `sweagent/agent/history_processors.py`
>     """How many steps to keep between updating the number of observations to keep.
>     This is useful for caching, as we want to remove more and more messages, but every
>     time we change the history, we need to cache everything again.
>     Effectively, we will now keep between `n` and `n+polling` observations.
>     """

### 6. technique: Stale file views are collapsed: only the most recent window shown for each file stays in history; earlier windows of the same file become "Outdated window with N lines omitted".
file: `sweagent/agent/history_processors.py`
>     """For each value in history, keep track of which windows have been shown.
>     We want to mark windows that should stay open (they're the last window for a particular file)
>     Then we'll replace all other windows with a simple summary of the window (i.e. number of lines)
>     """
file: `sweagent/agent/history_processors.py`
>                         + f"Outdated window with {len(matches)} lines omitted...\n"

### 7. technique: The first `submit` does not submit; it returns a review checklist plus the full diff (rerun the repro script, delete it, revert test-file edits), and only a later call actually submits.
file: `tools/review_on_submit_m/bin/submit`
>     if not args.force and current_stage != n_stages:
>         message = submit_review_messages[current_stage]
>         message = message.replace("{{diff}}", patch)
file: `config/default.yaml`
>           3. If you have modified any TEST files, please revert them to the state they had before you started fixing the issue.
>             You can do this with `git checkout -- /path/to/test/file.py`. Use below <diff> to find the files you need to revert.
>           4. Run the submit command again to confirm.

### 8. technique: Format errors, blocklisted commands and bash syntax errors are not executed; the model is re-queried with an error template up to 3 times, and on fatal errors the agent still extracts and autosubmits the current diff.
file: `sweagent/agent/agents.py`
>     max_requeries: int = 3
file: `sweagent/agent/agents.py`
>         """Forward the model and handle errors, requerying the model if we can.
>         For example, if the model outputs a bash command that has syntax errors,
>         we will not execute it but requery the model for a corrected command.
file: `sweagent/agent/agents.py`
>         """For most exceptions, we attempt to still extract the patch and submit that.
>         This means we send the `submit` command to the runtime and parse the output.
>         """
file: `sweagent/tools/tools.py`
>     blocklist: list[str] = [
>         "vim",
>         "vi",
>         "emacs",
>         "nano",

### 9. technique: Per-step best-of-n: sample 4 candidate actions, drop unparseable and duplicate ones, sample up to 10 when an edit is proposed, then pick by pairwise LLM comparison ("first"/"second").
file: `sweagent/agent/action_sampler.py`
>     min_n_samples: int = 4
>     max_n_samples: int = 10
file: `sweagent/agent/action_sampler.py`
>         if self.contains_edits(completions) and self.config.min_n_samples < self.config.max_n_samples:
>             self._logger.debug("Edits were proposed, will sample more")
file: `sweagent/agent/action_sampler.py`
>     If you think the first action is better, respond with "first".
>     If you think the second action is better, respond with "second".
>     The last line of your response MUST be "first" or "second".

### 10. technique: Whole-attempt retry loop: an LLM reviewer scores each submission 5 times (mean, minus a penalty for non-submitted exits, optionally minus k std); attempts stop at an accept score, max attempts or budget, and ties go to the submission with fewest API calls.
file: `sweagent/agent/reviewer.py`
>     n_sample: int = 5
>     reduce_by_std: float = 0.0
file: `sweagent/agent/reviewer.py`
>         accept = sum(accepts) / len(accepts) - penalty
>         std = np.std(accepts).item()
>         if self._config.reduce_by_std > 0:
>             accept -= std * self._config.reduce_by_std
file: `sweagent/agent/reviewer.py`
>         # If there are multiple submissions with the same score, choose the shortest one
>         max_indices = sorted(max_indices, key=lambda i: self._submissions[i].model_stats.api_calls or float("inf"))

### 11. technique: A file-map viewer prints a Python file with function bodies of 5+ lines elided (via tree-sitter), giving structure without full content.
file: `tools/filemap/bin/filemap`
>     description="Print the contents of a Python file, skipping lengthy function and method definitions."
file: `tools/filemap/bin/filemap`
>     # Only elide if it's sufficiently long
>     if node.end_point[0] - node.start_point[0] >= 5
