---
repo: RealLcz__MGM
url: https://github.com/RealLcz/MGM
commit: 1f982f760c3bc6678c93589fb01e36224c008f0e
studied: 2026-11-16
files_read: [README.md, config.yaml, hgm.py, self_improve_step.py, prompts/self_improvement_prompt.py, SWEbench_Pro/README.md]
---
A self-improving coding-agent research system (extending the Huxley Gödel Machine / DGM line) that grows a tree of agent versions, each produced by an LLM diagnosing run logs and patching the agent's own code, evaluated on SWE-bench and Polyglot.

## Items

### 1. technique: Cross-lineage self-improvement: pick a peer agent version that attempted a shared task; when exactly one solved it, the failing version is improved using the succeeding one's logs as capability donor, and the child attaches to the failing lineage
file: `hgm.py`
>                 # Strategy C primary/context selection rule:
>                 #   * If exactly one side solved the shared task, the **failing**
>                 #     side is Primary (the one we want to upgrade) and the
>                 #     **succeeding** side is Context (capability donor). The new
>                 #     child agent is attached as a descendant of Primary so the
>                 #     evolutionary lineage of the failing agent receives the
>                 #     transferred general skill.
>                 #   * If both sides failed, fall back to "higher overall utility
>                 #     = Primary" so we keep evolving the stronger lineage.
file: `README.md`
> | **A** | Clonal Mutation | Improve from a single failed task on the selected node |
> | **B** | Reaction-norm Mutation | Compare two tasks on the same node (requires ≥2 evals) |
> | **C** | Cross-lineage Hybridization | Transfer capability from a peer lineage that solved a shared task |
file: `config.yaml`
>   weight_a: 0.1
>   weight_b: 0.45
>   weight_c: 0.45

### 2. technique: Choose which agent version to expand by Thompson sampling over the pass/fail evaluations of each node's descendants (clade-level, not the node's own score), and expand only when evaluations^alpha exceeds the tree size, otherwise spend budget measuring
file: `hgm.py`
>     def TS_sample(evals):
>         alphas = [1 + np.sum(de) for de in evals]
>         betas = [1 + len(de) - np.sum(de) for de in evals]
file: `hgm.py`
>             decendant_evals = [
>                 node.get_decendant_evals(num_pseudo=opt_cfg.n_pseudo_descendant_evals)
>                 for node in nodes
>             ]
>             selected_node = nodes[TS_sample(decendant_evals)]
file: `hgm.py`
>             if (
>                 hgm_utils.n_task_evals**opt_cfg.alpha
>                 >= len(hgm_utils.nodes) - 1 + n_pending_expands
file: `hgm.py`
>                 n_pending_expands += 1

### 3. technique: The self-improvement prompt forbids overfitting the agent to the diagnosed task: no hard-coded repo/file names or keyword tables, no copying the donor's diff, decisions computed at runtime, and the change must be wired into the live tool path so it is not dead code
file: `prompts/self_improvement_prompt.py`
> - "implementation_suggestion": Describe what to add or change in Primary's code. Prefer extending existing tools over inventing redundant ones. The mechanism must be GENERAL: it may NOT hard-code repo/file/library names or static "bug-category" keyword tables derived from this task, and it must NOT copy Context's exact diff. Decisions must be computed at runtime from the problem statement and repo state (e.g. files named in the failing test or traceback, files the agent actually opened, symbols quoted in the issue, the diff itself). State explicitly where it wires into `forward()` or the live tool path so it is not dead code.

### 4. technique: Run logs fed to the diagnosing model are clipped by keeping the head and tail halves and omitting the middle, with separate caps of 60000 chars for agent logs, 30000 for eval logs and 20000 for patches
file: `prompts/self_improvement_prompt.py`
> MD_LOG_CLIP_MAX_LEN = 60000
> EVAL_LOG_CLIP_MAX_LEN = 30000
> PREDICTED_PATCH_CLIP_MAX_LEN = 20000
> 
> 
> def _clip_text_for_joint(s, max_len=30000):
>     if s is None:
>         return ""
>     if len(s) <= max_len:
>         return s
>     half = max_len // 2
>     return s[:half] + "\n\n... [log truncated: middle omitted] ...\n\n" + s[-half:]

### 5. instance: When comparing self-improvement strategies, the baseline strategy is kept on the same task-grounded diagnosis path as the new ones rather than special failure-type prompts, so the comparison isolates the strategy (unmeasured)
file: `prompts/self_improvement_prompt.py`
>     # Fairness across self-improvement strategies: keep Strategy A on the same
>     # task-grounded diagnosis path as Strategies B/C, rather than switching to
>     # special failure-type prompts such as stochasticity or empty-patch handling.

### 6. finding: An evolved node scored 210 / 225 (93.3%) on the full Polyglot evaluation, by language from C++ 25/26 to Java 43/47
file: `README.md`
> | **Overall** | **210 / 225 resolved (93.3%)** |
> | C++ | 25 / 26 |
> | Go | 36 / 39 |
> | Java | 43 / 47 |
limits: the README labels the table "Example" and does not state which node, model, run or how the node was selected; no HGM-baseline or seed-agent comparison given; single evaluation.
