---
repo: anthropics__skills
url: https://github.com/anthropics/skills
commit: ca45fc496a3436251f191354091d557da31c15b5
studied: 2026-11-16
files_read: [README.md, spec/agent-skills-spec.md, skills/skill-creator/SKILL.md, skills/skill-creator/agents/grader.md, skills/skill-creator/scripts/run_loop.py, skills/skill-creator/scripts/run_eval.py, skills/skill-creator/scripts/improve_description.py, skills/skill-creator/scripts/aggregate_benchmark.py, skills/claude-api/shared/agent-design.md, skills/claude-api/shared/evals/eval-audit.md, skills/claude-api/shared/prompt-caching.md, skills/mcp-builder/reference/node_mcp_server_v2.md, skills/mcp-builder/reference/evaluation.md]
---
Anthropic's collection of example Agent Skills (folders with a SKILL.md plus scripts and references), including a skill-creator that evaluates and tunes skills, and a large claude-api reference skill with agent design, caching and eval guidance.

## Items

### 1. technique: Skill description tuning loop: stratified 60/40 train/held-out split, each query run 3 times against a 0.5 trigger-rate threshold, up to 5 rewrites, best description chosen by held-out score
file: `skills/skill-creator/SKILL.md`
> It splits the eval set into 60% train and 40% held-out test, evaluates the current description (running each query 3 times to get a reliable trigger rate), then calls Claude to propose improvements based on what failed.
file: `skills/skill-creator/scripts/run_loop.py`
> def split_eval_set(eval_set: list[dict], holdout: float, seed: int = 42) -> tuple[list[dict], list[dict]]:
>     """Split eval set into train and test sets, stratified by should_trigger."""
file: `skills/skill-creator/scripts/run_loop.py`
>    parser.add_argument("--max-iterations", type=int, default=5, help="Max improvement iterations")
>     parser.add_argument("--runs-per-query", type=int, default=3, help="Number of runs per query")
>     parser.add_argument("--trigger-threshold", type=float, default=0.5, help="Trigger rate threshold")
>     parser.add_argument("--holdout", type=float, default=0.4, help="Fraction of eval set to hold out for testing (0 to disable)")
file: `skills/skill-creator/scripts/run_loop.py`
>     # Find the best iteration by TEST score (or train if no test set)
>     if test_set:
>         best = max(history, key=lambda h: h["test_passed"] or 0)

### 2. technique: Trigger detection reads the stream: the first tool_use block decides, returning true as soon as the skill name appears in the partial Skill/Read input and false on any other tool
file: `skills/skill-creator/scripts/run_eval.py`
>                         if se_type == "content_block_start":
>                             cb = se.get("content_block", {})
>                             if cb.get("type") == "tool_use":
>                                 tool_name = cb.get("name", "")
>                                 if tool_name in ("Skill", "Read"):
>                                     pending_tool_name = tool_name
>                                     accumulated_json = ""
>                                 else:
>                                     return False

### 3. technique: Rewrites over the 1024-character description limit trigger one fresh call that quotes the too-long version and asks for a shorter one keeping trigger words
file: `skills/skill-creator/scripts/improve_description.py`
>     if len(description) > 1024:
>         shorten_prompt = (
>             f"{prompt}\n\n"
>             f"---\n\n"
>             f"A previous attempt produced this description, which at "
>             f"{len(description)} characters is over the 1024-character hard limit:\n\n"

### 4. idea: Trigger evals need near-miss negatives sharing keywords with the skill; obviously irrelevant negatives test nothing
file: `skills/skill-creator/SKILL.md`
> For the **should-not-trigger** queries (8-10), the most valuable ones are the near-misses — queries that share keywords or concepts with the skill but actually need something different. Think adjacent domains, ambiguous phrasing where a naive keyword match would trigger but shouldn't, and cases where the query touches on something the skill does but in a context where another tool is more appropriate.

### 5. technique: Skill evaluation runs with-skill and baseline (no skill, or snapshotted old skill) in parallel and reports mean/stddev per configuration plus the pass-rate, time and token delta
file: `skills/skill-creator/SKILL.md`
> For each test case, spawn two subagents in the same turn — one with the skill, one without.
file: `skills/skill-creator/scripts/aggregate_benchmark.py`
>     delta_pass_rate = primary.get("pass_rate", {}).get("mean", 0) - baseline.get("pass_rate", {}).get("mean", 0)
>     delta_time = primary.get("time_seconds", {}).get("mean", 0) - baseline.get("time_seconds", {}).get("mean", 0)
>     delta_tokens = primary.get("tokens", {}).get("mean", 0) - baseline.get("tokens", {}).get("mean", 0)

### 6. idea: An LLM grader should also critique the assertions: a pass on a non-discriminating assertion creates false confidence
file: `skills/skill-creator/agents/grader.md`
> You have two jobs: grade the outputs, and critique the evals themselves. A passing grade on a weak assertion is worse than useless — it creates false confidence. When you notice an assertion that's trivially satisfied, or an important outcome that no assertion checks, say so.

### 7. idea: When a skill's test runs all write the same helper script, bundle that script into the skill
file: `skills/skill-creator/SKILL.md`
> If all 3 test cases resulted in the subagent writing a `create_docx.py` or a `build_chart.py`, that's a strong signal the skill should bundle that script. Write it once, put it in `scripts/`, and tell the skill to use it.

### 8. instance: Three-level progressive disclosure for skills: always-loaded metadata, body on trigger, bundled resources on demand (unmeasured)
file: `skills/skill-creator/SKILL.md`
> 1. **Metadata** (name + description) - Always in context (~100 words)
> 2. **SKILL.md body** - In context whenever skill triggers (<500 lines ideal)
> 3. **Bundled resources** - As needed (unlimited, scripts can execute without loading)

### 9. idea: Start agents with bash for breadth; promote an action to a dedicated tool when the harness must gate, render, audit or parallelize it
file: `skills/claude-api/shared/agent-design.md`
> A **bash tool** gives Claude broad programmatic leverage - it can perform almost any action. But it gives the harness only an opaque command string, the same shape for every action. Promoting an action to a **dedicated tool** gives the harness an action-specific hook with typed arguments it can intercept, gate, render, or audit.
file: `skills/claude-api/shared/agent-design.md`
> **Rule of thumb:** Start with bash for breadth. Promote to dedicated tools when you need to gate, render, audit, or parallelize the action.

### 10. idea: Keep the cached prefix frozen: inject dynamic context and mode changes as later messages, never by editing the system prompt or swapping tools or models
file: `skills/claude-api/shared/prompt-caching.md`
> **Keep the system prompt frozen.** Don't interpolate "current date: X", "mode: Y", "user name: Z" into the system prompt - those sit at the front of the prefix and invalidate everything downstream.
file: `skills/claude-api/shared/prompt-caching.md`
> If you need "modes", don't swap the tool set - give Claude a tool that records the mode transition, or pass the mode as message content. Serialize tools deterministically (sort by name).

### 11. idea: Cache regressions are silent; keep a standing check that a second identical request reads from cache
file: `skills/claude-api/shared/prompt-caching.md`
> The `usage` fields are the only ground truth that caching is working. Re-check them whenever prompt-assembly code changes, and prefer a standing check - an integration-test assertion that a second identical request shows `cache_read_input_tokens > 0`, or monitoring on the usage fields - over a one-time look.

### 12. idea: Never use one model's outputs as gold when comparing it to another; reference-match then rewards imitation
file: `skills/claude-api/shared/evals/eval-audit.md`
> If the expected outputs are a model's outputs, reference-match scoring rewards *imitating that model*, not being right; this is worst in a migration, where gold derived from the incumbent makes the incumbent look best by construction and penalises a successor for every stylistic difference.

### 13. idea: Behavior evals need both directions (should act and should not act), or an always-act policy scores perfectly
file: `skills/claude-api/shared/evals/eval-audit.md`
> **Both-directions coverage.** An eval for "does the agent search when it should" also needs "does the agent *not* search when it shouldn't"; otherwise always-search scores perfectly and one-sided evals produce one-sided optimisation.

### 14. idea: Agentic eval prompts should give the symptom a user would report, not the log line or file that hands over the investigation
file: `skills/claude-api/shared/evals/eval-audit.md`
> If it already includes the log line, the failing test name, or the file, the eval measures whether the model can read a hint, not find one. Give the agent what a user would plausibly report and let it fetch the rest.

### 15. instance: Cap MCP tool responses at 25,000 characters by returning fewer items with a next_offset, never by cutting text (unmeasured)
file: `skills/mcp-builder/reference/node_mcp_server_v2.md`
> Cap responses with a `CHARACTER_LIMIT` (25,000 characters is a good default). Stay under it by returning **fewer items**, never by cutting text: `next_offset` then points at the first item left out, and the JSON text still matches `structuredContent`.

### 16. instance: MCP server evals use 10 read-only, independent questions with stable answers, each needing many tool calls (unmeasured)
file: `skills/mcp-builder/reference/evaluation.md`
> - Create 10 human-readable questions
> - Questions must be READ-ONLY, INDEPENDENT, NON-DESTRUCTIVE
> - Each question requires multiple tool calls (potentially dozens)
