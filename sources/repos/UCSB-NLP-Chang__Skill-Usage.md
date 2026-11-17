---
repo: UCSB-NLP-Chang__Skill-Usage
url: https://github.com/UCSB-NLP-Chang/Skill-Usage
commit: 03446d16f7b659ccc93ac5bd512f62e9b7fabb45
studied: 2026-11-16
deepened: 2026-11-16
files_read: [README.md, data/find-skills/SKILL.md, scripts/query_specific_refinement.py, scripts/query_agnostic_refinement.py, scripts/judge_skill_coverage.py, scripts/check_skill_usage.py, scripts/prepare_experiment.py, search_server/http_server.py, search_server/semantic_search.py, scripts/calculate_results.py, scripts/eval_retrieval.py, scripts/retrieve_skills.py, scripts/select_top_k_skills.py, scripts/sweep_retrieval.py, search_server/index_builder.py, search_server/bm25_search.py, experiments/configs/skillsbench/claude.yaml, experiments/configs/terminalbench/qwen.yaml, scripts/skill-finder-task-template/task.toml, scripts/skill-finder-task-template/tests/test.sh, data/find-skills-keyword/SKILL.md, scripts/rewrite_dockerfile.py, data/task_queries.json, .claude/skills/skill-creator/SKILL.md, .claude/skills/skill-creator/scripts/run_loop.py, .claude/skills/skill-creator/scripts/run_eval.py, .claude/skills/skill-creator/scripts/improve_description.py, .claude/skills/skill-creator/agents/grader.md, .claude/skills/skill-creator/agents/analyzer.md, .claude/skills/skill-creator/agents/comparator.md, .claude/skills/harbor/SKILL.md]
---
Code for the paper "How Well Do Agentic Skills Work in the Wild": evaluates agent skill (SKILL.md) use from force-loaded curated skills down to agentic retrieval from a 34k real-world skill pool, plus two skill-refinement methods. The repo holds the harness, not the result tables.

## Items

### 1. idea: Skill benefits measured with hand-curated skills overstate real use: as settings get more realistic (distractors, retrieval from a large noisy pool), benefits degrade because agents struggle to select, retrieve and adapt skills.
file: `README.md`
> - Skill benefits **degrade consistently** as settings become more realistic
> - Agents struggle to **select**, **retrieve**, and **adapt** skills
> - **Query-specific refinement** substantially recovers lost performance

### 2. technique: Evaluate skills on a realism ladder: force-loaded upper bound, curated (agent chooses), curated plus distractors, no-skills baseline, and agent-retrieved top-5 from a 34k pool with or without the curated skills.
file: `README.md`
> | `force_loaded` | All curated skills force-loaded into context (upper bound) |
> | `curated` | Original curated skills, agent decides which to load |
> | `curated_w_distractors` | Curated skills + distractor skills from 34k pool |
> | `no_skills` | No skills provided (baseline) |
> | `retrieved_w_curated` | Agent retrieves top-5 from 34k pool (curated included) |
> | `retrieved_wo_curated` | Agent retrieves top-5 from 34k pool (curated removed) |

### 3. technique: Query-specific skill refinement: an agent attempts the target task while consulting retrieved skills, notes what helped or misled, then composes new task-specific skills (single iteration, no verifier access, subagents must also get the skills).
file: `scripts/query_specific_refinement.py`
> You are a skill refinement agent. Your goal is to attempt the target task \
> using the retrieved skills, observe which parts of the skills help and which \
> don't, and then create improved refined skills based on that experience.
file: `scripts/query_specific_refinement.py`
> - **Compose, don't copy.** The refined skills do not need to cover all information in the \
> retrieved skills. Instead, extract and compose the useful, relevant parts and combine them \
> into coherent skills. There is no limit on the number of skills you create — you can \
> create more or fewer than the number of retrieved skills. Focus on quality and relevance.

### 4. technique: Query-agnostic refinement improves each unique skill once, independent of any task, via skill-creator self-generated test queries and A/B testing, with a per-model cache, then copies it back to every task using it.
file: `scripts/query_agnostic_refinement.py`
> 1. Finds unique skills across all tasks (deduplicating by name)
> 2. Improves each unique skill independently using skill-creator
> 3. Copies improved skills back to all tasks that use them
>
> A per-model cache avoids re-refining skills that have already been improved.
file: `scripts/query_agnostic_refinement.py`
> methodology to generate sample test queries, then evaluate the skill using A/B testing \
> as described in the guide. Finally, improve the skill based on what you find.

### 5. technique: Skill search for agents fuses BM25 and embedding results with reciprocal rank fusion (k = 60, weighted per source), and semantic score blends summary and content embeddings with content weight 0.05.
file: `search_server/http_server.py`
>     k = 60
>
>     for rank, r in enumerate(kw_results):
>         sid = r["skill_id"]
>         rrf_scores[sid] = rrf_scores.get(sid, 0) + keyword_weight / (k + rank + 1)
file: `search_server/semantic_search.py`
>                  content_weight: float = 0.05):
file: `search_server/semantic_search.py`
>             scores = (1 - w) * summary_scores + w * content_scores

### 6. technique: Agentic skill retrieval is itself a skill: the agent splits the task into sub-tasks, queries keyword/semantic/hybrid endpoints per sub-task, inspects 100-word snippets or full details, and selects 10 skills.
file: `data/find-skills/SKILL.md`
> Break the task into concrete sub-tasks. For example, "build a REST API with auth and tests" becomes:
file: `data/find-skills/SKILL.md`
> From the search results, select 10 skills total across all sub-tasks. Prioritize:
file: `data/find-skills/SKILL.md`
> - `skill_md_snippet`: first 100 words of the skill's documentation

### 7. technique: Skill use is measured from trajectories by counting non-error Skill tool calls plus Read calls on paths matching /skills/; skill-set coverage of a task is scored 1-5 by an LLM judge returning covered and gaps.
file: `scripts/check_skill_usage.py`
> Detects skill usage via:
> 1. Skill tool calls (function_name == "Skill")
> 2. Read tool calls on skill-related file paths
file: `scripts/judge_skill_coverage.py`
> Respond with ONLY a JSON object, no explanation:
> {"score": <1|2|3|4|5>, "covered": "<what the skills cover>", "gaps": "<what is missing>"}"""

### 8. technique: Reported scores are mean and std across runs: each task's trials are randomly assigned (seed 42) to n runs, n being the most common trial count per task, per-run averages are taken, and the std uses ddof=1.
file: `scripts/calculate_results.py`
> Groups trials by task, randomly splits into runs, computes per-run averages,
> then reports mean and std across runs.
file: `scripts/calculate_results.py`
>     overall_mean = float(np.mean(run_avgs))
>     overall_std = float(np.std(run_avgs, ddof=1)) if len(run_avgs) > 1 else 0.0
file: `scripts/calculate_results.py`
>     parser.add_argument("--seed", type=int, default=42, help="Random seed for grouping trials into runs")

### 9. technique: Skill retrieval is scored on its own, before any end-task run: retrieved skill lists are compared with a ground-truth task-to-curated-skill mapping by recall@k, precision@k and MRR, and hybrid retrieval weights are swept against the same ground truth.
file: `scripts/eval_retrieval.py`
> """Evaluate skill retrieval performance (recall@k, precision@k, MRR).
file: `scripts/eval_retrieval.py`
> def recall_at_k(retrieved: list[str], gt: set[str], k: int) -> float:
>     if not gt:
>         return 0.0
>     top_k = set(retrieved[:k])
>     return len(top_k & gt) / len(gt)
file: `scripts/sweep_retrieval.py`
> """Sweep content weights for hybrid retrieval and evaluate.

### 10. technique: Skill finding runs as its own sandboxed agent task before the real task: the agent writes up to 10 skill ids ranked by relevance to found_skills.json under an always-pass verifier, the list is cut to top-k, and the same skills folder is copied into every agent's skill path.
file: `scripts/retrieve_skills.py`
>         "Read the task description in task_instruction.md. Find relevant skills for "
>         "completing this task. Aim for 10 relevant skills.\n\n"
>         f"Finally, list all found skill_id in {path} as a JSON "
>         "array of strings, sorted by relevance (most relevant first)."
file: `scripts/skill-finder-task-template/tests/test.sh`
> echo "1" > /logs/verifier/reward.txt
file: `scripts/select_top_k_skills.py`
> """Copy tasks-found-skills/ to tasks-found-skills-k/ keeping only the top-k skills per task.
file: `scripts/rewrite_dockerfile.py`
> COPY skills /root/.claude/skills
> COPY skills /root/.codex/skills

### 11. technique: Skill description trigger optimization (vendored skill-creator): the eval set is split by should_trigger into train and a 0.4 holdout, each query runs 3 times against a 0.5 trigger-rate threshold, up to 5 rewrite iterations, and the best description is picked by test score.
file: `.claude/skills/skill-creator/scripts/run_loop.py`
>     parser.add_argument("--max-iterations", type=int, default=5, help="Max improvement iterations")
>     parser.add_argument("--runs-per-query", type=int, default=3, help="Number of runs per query")
>     parser.add_argument("--trigger-threshold", type=float, default=0.5, help="Trigger rate threshold")
>     parser.add_argument("--holdout", type=float, default=0.4, help="Fraction of eval set to hold out for testing (0 to disable)")
file: `.claude/skills/skill-creator/scripts/run_loop.py`
>     # Find the best iteration by TEST score (or train if no test set)
>     if test_set:
>         best = max(history, key=lambda h: h["test_passed"] or 0)

### 12. instance: The description rewriter is told to generalize from failures to categories of user intent rather than list specific queries, because descriptions are injected into every query, and to stay around 100-200 words under a 1024-character hard limit (unmeasured).
file: `.claude/skills/skill-creator/scripts/improve_description.py`
> 2. The list might get loooong and it's injected into ALL queries and there might be a lot of skills, so we don't want to blow too much space on any given description.
file: `.claude/skills/skill-creator/scripts/improve_description.py`
> Concretely, your description should not be more than about 100-200 words, even if that comes at the cost of accuracy. There is a hard limit of 1024 characters — descriptions over that will be truncated, so stay comfortably under it.

### 13. instance: Skill-writing guidance: Claude tends to undertrigger skills, so descriptions should be a little pushy; skills load in three levels (metadata about 100 words always, body under 500 lines on trigger, bundled resources as needed) (unmeasured).
file: `.claude/skills/skill-creator/SKILL.md`
> - **description**: When to trigger, what it does. This is the primary triggering mechanism - include both what the skill does AND specific contexts for when to use it. All "when to use" info goes here, not in the body. Note: currently Claude has a tendency to "undertrigger" skills -- to not use them when they'd be useful. To combat this, please make the skill descriptions a little bit "pushy". So for instance, instead of "How to build a simple fast dashboard to display internal Anthropic data.", you might write "How to build a simple fast dashboard to display internal Anthropic data. Make sure to use this skill whenever the user mentions dashboards, data visualization, internal metrics, or wants to display any kind of company data, even if they don't explicitly ask for a 'dashboard.'"
file: `.claude/skills/skill-creator/SKILL.md`
> 1. **Metadata** (name + description) - Always in context (~100 words)
> 2. **SKILL.md body** - In context whenever skill triggers (<500 lines ideal)
> 3. **Bundled resources** - As needed (unlimited, scripts can execute without loading)

### 14. instance: When iterating on a skill, explain the why instead of ALWAYS/NEVER rules, and bundle a script when test transcripts show every run independently writing the same helper (unmeasured).
file: `.claude/skills/skill-creator/SKILL.md`
> 4. **Look for repeated work across test cases.** Read the transcripts from the test runs and notice if the subagents all independently wrote similar helper scripts or took the same multi-step approach to something. If all 3 test cases resulted in the subagent writing a `create_docx.py` or a `build_chart.py`, that's a strong signal the skill should bundle that script. Write it once, put it in `scripts/`, and tell the skill to use it. This saves every future invocation from reinventing the wheel.
file: `.claude/skills/skill-creator/SKILL.md`
> 3. **Explain the why.** Try hard to explain the **why** behind everything you're asking the model to do. Today's LLMs are *smart*. They have good theory of mind and when given a good harness can go beyond rote instructions and really make things happen. Even if the feedback from the user is terse or frustrated, try to actually understand the task and why the user is writing what they wrote, and what they actually wrote, and then transmit this understanding into the instructions. If you find yourself writing ALWAYS or NEVER in all caps, or using super rigid structures, that's a yellow flag — if possible, reframe and explain the reasoning so that the model understands why the thing you're asking for is important. That's a more humane, powerful, and effective approach.

### 15. instance: Skill evals run with-skill and baseline side by side; the grader also critiques the evals (a pass on a weak assertion creates false confidence, superficial evidence fails), and the analyzer flags assertions that pass in both configurations as not differentiating skill value (unmeasured).
file: `.claude/skills/skill-creator/SKILL.md`
> For each test case, spawn two subagents in the same turn — one with the skill, one without. This is important: don't spawn the with-skill runs first and then come back for baselines later. Launch everything at once so it all finishes around the same time.
file: `.claude/skills/skill-creator/agents/grader.md`
> You have two jobs: grade the outputs, and critique the evals themselves. A passing grade on a weak assertion is worse than useless — it creates false confidence. When you notice an assertion that's trivially satisfied, or an important outcome that no assertion checks, say so.
file: `.claude/skills/skill-creator/agents/analyzer.md`
> - Does it **always pass** in both configurations? (may not differentiate skill value)
