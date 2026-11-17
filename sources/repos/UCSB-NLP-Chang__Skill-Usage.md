---
repo: UCSB-NLP-Chang__Skill-Usage
url: https://github.com/UCSB-NLP-Chang/Skill-Usage
commit: 03446d16f7b659ccc93ac5bd512f62e9b7fabb45
studied: 2026-11-16
files_read: [README.md, data/find-skills/SKILL.md, scripts/query_specific_refinement.py, scripts/query_agnostic_refinement.py, scripts/judge_skill_coverage.py, scripts/check_skill_usage.py, scripts/prepare_experiment.py, search_server/http_server.py, search_server/semantic_search.py]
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
