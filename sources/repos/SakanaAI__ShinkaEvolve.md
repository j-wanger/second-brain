---
repo: SakanaAI__ShinkaEvolve
url: https://github.com/SakanaAI/ShinkaEvolve
commit: 8adc053a2ce4511ad2ac310e004c530a73fb974a
studied: 2026-11-16
files_read: [README.md, CHANGELOG.md, docs/core_concepts.md, docs/bandit_selection.md, docs/async_evolution.md, docs/agentic_usage.md, skills/shinka-run/SKILL.md, skills/shinka-inspect/SKILL.md, skills/shinka-inspect/scripts/inspect_best_programs.py, shinka/core/novelty_judge.py, shinka/core/sampler.py, shinka/core/async_runner.py, shinka/core/prompt_evolver.py, shinka/prompts/prompts_novelty.py, shinka/prompts/prompts_meta.py, shinka/prompts/prompts_diff.py, shinka/prompts/prompts_fix.py, shinka/prompts/prompts_prompt_evo.py, shinka/edit/apply_diff.py, shinka/llm/prioritization.py]
---
ShinkaEvolve is an LLM-driven evolutionary search framework: an ensemble of LLMs proposes patches to a seed program, an evaluator scores them, and an island-based program database, meta-memory and bandit model selection steer the next proposals. The repo states no benchmark numbers of its own (results are in the external paper).

## Items

### 1. technique: Novelty gate before evaluation: a candidate whose code embedding is too similar to programs on its island goes to an LLM judge (NOVEL / NOT_NOVEL, ignoring renames and formatting); rejected candidates are resampled up to a fixed number of attempts.
file: `shinka/core/novelty_judge.py`
>             if max_similarity <= self.similarity_threshold:
file: `shinka/prompts/prompts_novelty.py`
> - **NOVEL**: If the codes are meaningfully different
> - **NOT_NOVEL**: If the codes are essentially the same with only trivial differences

### 2. technique: Three-stage meta-memory: per-program summaries, then a running "global insights" scratchpad that must carry forward previous insights, then N recommendations that are appended to the mutation system prompt; refreshed every `meta_rec_interval` programs.
file: `shinka/prompts/prompts_meta.py`
>     "Make sure to incorporate the previous insights into the new insights.\n\n"
file: `shinka/prompts/prompts_meta.py`
>     "DO NOT RECOMMEND CHANGING THE EVALUATION CODE. ONLY "
>     "MAKE ALGORITHMIC RECOMMENDATIONS."
file: `shinka/core/sampler.py`
>         if meta_recommendations not in [None, "none"] and patch_type != "cross":
>             sys_msg += "\n\n# Potential Recommendations"

### 3. technique: Edits are confined to EVOLVE-BLOCK regions; code outside them is redacted from context as one-line placeholders, and a failed SEARCH/REPLACE returns the closest matching block, a diff, and whether it is editable, which is fed back verbatim into the retry message.
file: `shinka/prompts/prompts_diff.py`
> * You may only modify text that lies below a line containing "EVOLVE-BLOCK-START" and above the next "EVOLVE-BLOCK-END". Everything outside those markers is read-only.
file: `shinka/edit/apply_diff.py`
>             out.append("<… non-evolvable code omitted …>")
file: `shinka/edit/apply_diff.py`
>         region_status = "✓ editable" if in_editable else "✗ immutable"
file: `shinka/core/async_runner.py`
>                     patch_msg = f"The previous edit was not successful. Error: {error_str}\n\nTry again."

### 4. technique: Mutation-model routing by a UCB bandit whose reward score is blended with a normalized cheapness score via `cost_aware_coef` (0 = reward only, 1 = cost only), with epsilon mass on non-winning models.
file: `shinka/llm/prioritization.py`
>                     # additive blend: at k=1, only cost matters; at k=0, only reward
>                     k = self.cost_aware_coefficient
>                     scores = (1.0 - k) * scores + k * cost_ratio_scaled
file: `docs/bandit_selection.md`
> | `cost_aware_coef` | Blend between reward-driven UCB and cost-driven cheapness. `0` is reward-only, `1` is cost-only. | When API spend matters more than absolute quality. | When stronger models are under-sampled. |

### 5. technique: System prompts co-evolve with programs: an LLM rewrites the task system prompt from the top programs it produced, and prompts are sampled from an archive by UCB on their average improvement plus epsilon-greedy exploration.
file: `shinka/core/prompt_evolver.py`
>     UCB balances exploitation (high-fitness prompts) with exploration
>     (under-sampled prompts) using the formula:
>         UCB = avg_improvement + c * sqrt(log(N) / n)
file: `shinka/prompts/prompts_prompt_evo.py`
>     "Your goal is to improve the system prompt so that future code "
>     "generations achieve even higher scores.\n\n"

### 6. technique: A separate "fix" mutation mode is used when no correct parent exists: the LLM gets the failing program and its error output and is told correctness comes before performance.
file: `shinka/prompts/prompts_fix.py`
> # Fix Prompt - Used when no correct parent exists in the database
file: `shinka/prompts/prompts_fix.py`
> * Focus on making the program correct first - performance optimization is secondary.

### 7. technique: Open-ended runs must have a dollar cap: if no generation count is given the runner requires `max_api_costs` and runs until that cost limit is reached.
file: `shinka/core/async_runner.py`
>             assert self.evo_config.max_api_costs is not None, (
>                 "Max API costs must be specified if num_generations is not specified"
>             )

### 8. technique: A context-bundle skill for coding agents: top-k correct programs by score are written to one Markdown file with feedback and code truncated per program, so an agent loads a compact summary instead of browsing the run database.
file: `skills/shinka-inspect/SKILL.md`
> - Selects top-`k` correct programs (fallback to top-`k` overall if no correct rows)
> - Writes one Markdown bundle with metadata, ranking table, feedback, and code snippets
file: `skills/shinka-inspect/scripts/inspect_best_programs.py`
>     return text[:max_chars] + "\n# ... truncated ...", True

### 9. instance: Agent skill wraps a long-running search as human-gated batches: ask for budget and config before each batch and turn user feedback into a revised system prompt, unless explicitly told to run autonomously. (unmeasured)
file: `skills/shinka-run/SKILL.md`
> - Default mode: human-in-the-loop between batches.
file: `skills/shinka-run/SKILL.md`
> - Turn user feedback into a revised system prompt and pass it via `--set evo.task_sys_msg=...` in the next `shinka_run` call.
