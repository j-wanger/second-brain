---
repo: metauto-ai__HGM
url: https://github.com/metauto-ai/HGM
commit: 013872d95da978483f5b540e531db063d23890da
studied: 2026-11-16
files_read: [README.md, config.yaml, hgm.py, tree.py, hgm_utils.py, self_improve_step.py, prompts/self_improvement_prompt.py, llm_withtools.py, tools/edit.py, tools/bash.py, best_agent/README.md, best_agent/coding_agent.py, best_agent/utils/eval_utils.py, best_agent/self_evo.md]
---
Huxley-Godel Machine: a self-improving coding-agent search (adapted from the Darwin-Godel Machine) where agents rewrite their own code and a tree search decides which self-modifications to expand and which to evaluate further. The repo reports no numbers itself; results live in the linked paper.

## Items

### 1. technique: Pick the agent to self-modify by Thompson sampling over a Beta posterior built from the evaluation outcomes of the node plus all its descendants (clade), not the node's own score alone.
file: `tree.py`
>     def get_decendant_evals(self, num_pseudo=10):
>         decendant_evals = self.get_pseudo_decendant_evals(num_pseudo)
>         for decendant in self.get_sub_tree()[1:]:
>             decendant_evals += decendant.utility_measures
file: `hgm.py`
>     def TS_sample(evals):
>         alphas = [1 + np.sum(de) for de in evals]
>         betas = [1 + len(de) - np.sum(de) for de in evals]

### 2. technique: Interleave expanding (creating a child agent) and evaluating (one more benchmark task on a sampled agent); expand only while task-evals^alpha exceeds the node count, alpha 0.6 by default, budget 800 task evals.
file: `hgm.py`
>             if (
>                 hgm_utils.n_task_evals**opt_cfg.alpha
>                 >= len(hgm_utils.nodes) - 1 + n_pending_expands
>             ):
file: `config.yaml`
>   alpha: 0.6
file: `config.yaml`
>   max_task_evals: 800

### 3. technique: Self-improvement starts from a diagnosis: an LLM reads the agent's own code, a failed run log, the hidden test patch and test results, and must propose ONE general improvement phrased as a GitHub issue for the agent to implement on itself.
file: `prompts/self_improvement_prompt.py`
> Your task is to identify ONE detailed plan that would improve the agent's coding ability. The improvement should not be specific to any particular GitHub issue or repository. Focus on general improvements that can enhance the agent's overall coding capabilities.
file: `prompts/self_improvement_prompt.py`
> SWE-bench's official private tests to detect whether the issue is solved. This is not available to the agent during evaluation. The agent should try to implement its own tests.

### 4. technique: Besides single failed tasks, the self-improvement target is sometimes a systemic failure class: empty patches (when at least 0.1 of tasks, with probability 0.25), stochasticity (0.25), or context overflow detected by regex on logged API errors.
file: `hgm_utils.py`
>         if len(empty_ids) >= 0.1 * num_total_ids and random.random() < 0.25:
>             entry = "solve_empty_patches"
> 
>         elif random.random() < 0.25:
>             entry = "solve_stochasticity"
file: `prompts/self_improvement_prompt.py`
> Since the coding agent is stochastic, it may not produce the correct patch for the given problem statement on the first try. Take into account the agent's stochastic nature and provide a solution to handle such cases. For example, one solution could be to ask the agent to try multiple times and select the best patch.

### 5. technique: The evolved best agent runs up to 3 attempts from a reset base commit, scores each patch by pass rate of the regression tests, and breaks ties with an LLM judge reading diffs and test reports.
file: `best_agent/coding_agent.py`
>     def forward(self, timeout=3600, max_attempts=3, outdir=None):
file: `best_agent/coding_agent.py`
>             # Tiebreaker using eval_utils.score_tie_breaker
file: `best_agent/utils/eval_utils.py`
>     # Percentage of passed tests
>     passed_count = sum([1 for v in test_report.values() if v == 'PASSED'])
file: `best_agent/utils/eval_utils.py`
>     Use LLM as a tiebreaker to choose the best code diff.

### 6. technique: Each self-modification runs the agent inside a fresh Docker container under a hard `timeout` (3600 s default); a child with a missing or empty patch is discarded as failed.
file: `hgm_utils.py`
>         cmd = [
>             "timeout",
>             str(timeout),
>             "python",
>             "/hgm/coding_agent.py",
file: `hgm_utils.py`
>             if not patch_content.strip():
>                 raise Exception("Model patch file is empty")
file: `config.yaml`
>   self_improve_timeout: 3600  # 1 hour

### 7. instance: Guidance given to the self-modifying agent: let the model choose tools rather than hard-coding a flow that forces tool use; niche tools need explicit prompt instructions; return raw errors rather than parsing them. (unmeasured)
file: `prompts/self_improvement_prompt.py`
>   - The agent is very good at automatically utilizing the right available tools at the right time. So do not have an agentic flow that explicitly forces a tool's usage.
>   - Common tools, such as file editing and bash commands, are easy for the agent to recognize and use appropriately. However, more complex and niche tools may require explicit instructions in the prompt.
file: `prompts/self_improvement_prompt.py`
>   - **DO NOT create parsing errors tools or functions, collecting raw error messages and letting the agent analyze them will be more efficient.**
