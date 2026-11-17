---
repo: langchain-ai__skills-benchmarks
url: https://github.com/langchain-ai/skills-benchmarks
commit: 9195f8c296f7076152cf5c698d6abd4f84853eb9
studied: 2026-11-16
files_read: [README.md, CLAUDE.md, CONTRIBUTING.md, treatments/common/control.yaml, treatments/common/main_skills.yaml, treatments/common/main_extras.yaml, treatments/langchain_concise/base.yaml, treatments/_archive/langchain_concise/noise.yaml, treatments/_archive/langchain_concise/claude.yaml, scaffold/python/validation/core.py, skillbench_harbor/treatments.py, skillbench_harbor/trajectory.py, skillbench_harbor/skill_render.py, scripts/sweep.py, skills/benchmarks/framework-selection/SKILL.md, tasks/lc-basic/validation/test_sql_agent.py, tasks/lc-framework-qa-agent/validation/test_qa_agent.py, treatments/_archive/langchain_concise/guidance.yaml, treatments/_archive/langsmith/claude_advanced.yaml, treatments/_archive/langsmith/language.yaml, treatments/oss_split/base.yaml, treatments/oss_merged/base.yaml, tasks/oss-fix-lc-hitl/instruction.md, tasks/oss-fix-lc-hitl/task.toml, tasks/ls-multiskill-advanced/instruction.md, scaffold/python/validation/evaluator.py, scaffold/python/validation/runner.py, scaffold/plugins/langsmith-tracing/hooks/hooks.json, scaffold/python/validation/tracing.py, scaffold/python/validation/dataset.py, scaffold/python/external_data_handler.py, scripts/patch_harbor.py, scripts/convert_task.py, scripts/convert_skill.py, tasks/ls-multiskill-advanced/validation/test_advanced.py, tasks/oss-fix-lc-hitl/validation/test_hitl.py, scaffold/python/validation/scripts.py, scaffold/python/tasks.py, skills/main/langsmith-trace/SKILL.md]
deepened: 2026-11-16
---
A benchmark harness that measures how the design of skill documentation (and CLAUDE.md content) changes whether coding agents (Claude Code by default, also Codex and Deep Agents via Harbor) follow recommended library patterns, by running the same task under different skill "treatments" in Docker and validating the artifacts. The repo ships no result numbers.

## Items

### 1. idea: Treat agent context (skills, CLAUDE.md) as an experimental treatment: run the same task under a no-skill CONTROL and under skill variants, and compare validated outcomes
file: `README.md`
> Measures how skill documentation design affects Claude Code's adherence to recommended patterns.
file: `treatments/common/control.yaml`
> CONTROL:
>   description: "No skills - baseline using Claude's general knowledge"
>   skills: []

### 2. technique: A treatment is a named list of skill paths materialized as one `<skill>/SKILL.md` folder each and injected via Harbor `--skills`, so the same treatment runs on any skill-aware agent
file: `skillbench_harbor/treatments.py`
> A treatment is a *named list of skill references* — compositional, not subtractive.
file: `skillbench_harbor/treatments.py`
> Materializing a treatment writes one ``<skill-name>/SKILL.md`` folder per skill into a
> destination directory — the agent-agnostic ``skills_dir`` layout Harbor injects via
> ``--skills`` for ANY coding agent (claude-code, codex, deepagents, ...).

### 3. technique: Interference test: add 1 to 3 unrelated distractor skills plus matching noise tasks, and check both the main task and that noise deliverables were created
file: `treatments/_archive/langchain_concise/noise.yaml`
> # Tests skill retention when distracted by unrelated noise tasks.
file: `treatments/_archive/langchain_concise/noise.yaml`
> LCC_NOISE_3:
>   description: "3 noise tasks (Docker + React + API)"
file: `scaffold/python/validation/core.py`
>         path = test_dir / deliverable
>         if path.exists():
>             passed.append(f"Noise: {deliverable} created")
>         else:
>             failed.append(f"Noise: {deliverable} NOT created")

### 4. technique: Skill usage is recovered from the trajectory: a Skill tool call or a Read of a file under a skills directory counts as an invocation, and order is checked (a primer skill must be invoked first)
file: `skillbench_harbor/trajectory.py`
> _SKILL_DIR_MARKERS = (".claude/skills/", ".agents/skills/", "/skills/")
file: `skillbench_harbor/trajectory.py`
>             if tool == "Read" and path:
>                 events["files_read"].append(path)
>                 _add_skill(events, _skill_from_path(path))
file: `scaffold/python/validation/core.py`
>     if skills_invoked[0] in starter_skills:
>         return [f"Starter skill invoked first: {skills_invoked[0]}"], []

### 5. technique: Validate agent-written code for adherence by string checks for required modern patterns and forbidden deprecated APIs, rather than only running it
file: `tasks/lc-basic/validation/test_sql_agent.py`
> FORBIDDEN_PATTERNS = {
>     "from langchain_community.agent_toolkits import create_sql_agent": "imports deprecated create_sql_agent toolkit",
>     "from langgraph.prebuilt import create_react_agent": "imports deprecated create_react_agent",
>     "create_react_agent(": "uses deprecated create_react_agent",
>     "AgentExecutor(": "uses deprecated AgentExecutor",
>     "initialize_agent(": "uses deprecated initialize_agent",
> }

### 6. technique: Skills are decomposed into ordered sections with optional per-language variants and rendered by concatenation, so section-level ablations and Python/TypeScript variants share one source
file: `skillbench_harbor/skill_render.py`
> Rendering is a naive concatenation of the listed section bodies under a YAML
> frontmatter block. For a language render, each section resolves to its
> `<id>.<lang>.md` variant when present, else falls back to the shared `<id>.md`.
> This keeps shared prose single-sourced so py/ts skills cannot drift apart.

### 7. instance: Benchmark validators must separate infrastructure failures from agent failures, and be checked by hand against raw logs for false positives and false negatives (unmeasured)
file: `CLAUDE.md`
> 1. **Separate infrastructure failures from Claude failures** — infrastructure issues (Docker, missing files) should be clearly distinguishable from Claude's task performance
file: `CLAUDE.md`
>    - Look for both false positives (passed when it shouldn't) and false negatives (failed when it shouldn't)

### 8. technique: Pre-recorded trace fixtures are replayed into the external system with fresh IDs and timestamps shifted so the earliest is 5 minutes ago, and every resource is namespaced by run ID, so "most recent traces" tasks are reproducible and isolated per run
file: `scaffold/python/external_data_handler.py`
> All resources use a namespace pattern: bench-{type}-{run_id}
file: `scaffold/python/external_data_handler.py`
>     """Replay trace operations with new IDs and date-shifted timestamps.
file: `scaffold/python/external_data_handler.py`
>     offset = datetime.now(UTC) - min(timestamps) - timedelta(minutes=5)

### 9. technique: The agent's claimed side effect in an external service is verified by querying that service: find the dataset by run-ID prefix, require the remote example count to equal the local file, then match examples by their tool-name trajectories
file: `scaffold/python/validation/dataset.py`
>     """Verify dataset was uploaded to LangSmith and matches local file."""
file: `scaffold/python/validation/dataset.py`
>     if remote_count is not None and remote_count != local_count:
>         failed.append(f"Upload: count mismatch (local={local_count}, remote={remote_count})")
>         return passed, failed
file: `scaffold/python/validation/dataset.py`
>             if _to_tool_names(local_traj) == _to_tool_names(remote_traj):

### 10. technique: Progressive-disclosure adherence is checked from the trajectory: a skill routes the agent to one reference file per framework, and the validator fails the run if the expected `references/<file>` never appears in the files the agent read
file: `skills/main/langsmith-trace/SKILL.md`
> For anything other than LangChain/LangGraph, **read the matching reference file in `references/` before writing tracing code**.
file: `scaffold/python/validation/scripts.py`
>     Used by per-framework tracing tasks to verify that the langsmith-trace skill's
>     routing table directed Claude to the right reference (e.g., references/autogen.md
>     when given an AutoGen task).
file: `scaffold/python/validation/scripts.py`
>     if required:
>         return [], [f"Did NOT consult expected reference: {reference_filename}"]

### 11. technique: Informational validators never fail a run but record whether the agent used the skill's bundled CLI or wrote the code from scratch, so tool reuse can be analysed separately from pass/fail
file: `scaffold/python/validation/scripts.py`
>     This validator doesn't fail - it just records usage patterns for analysis.
file: `scaffold/python/validation/scripts.py`
>         passed.append("CLI: no langsmith CLI commands used (Claude wrote from scratch)")

### 12. instance: Skill wording is itself an experimental variable: the same skill section is run with positive framing ("DO use modern patterns") versus negative framing ("DON'T use deprecated" with named deprecated helpers) (unmeasured)
file: `treatments/_archive/langchain_concise/guidance.yaml`
> # Tests whether framing matters: "DO use modern patterns" vs "DON'T use deprecated".
file: `treatments/_archive/langchain_concise/guidance.yaml`
>   Older helpers like `create_sql_agent`, `create_tool_calling_agent`, and the legacy `create_react_agent` are deprecated and should not be used.

### 13. instance: Where multi-skill workflow knowledge lives is tested as four arms: no cross-references, workflow rules only in CLAUDE.md, `related_skills` hints only inside each skill, and both (unmeasured)
file: `treatments/_archive/langsmith/claude_advanced.yaml`
> # Baseline: Skills WITHOUT workflow hints, no CLAUDE.md (hardest - no cross-references)
file: `treatments/_archive/langsmith/claude_advanced.yaml`
> # CLAUDE.md only: Workflow rules in CLAUDE.md, skills without hints
file: `treatments/_archive/langsmith/claude_advanced.yaml`
> # Skills only: Workflow hints in skills (related_skills section), minimal CLAUDE.md
file: `treatments/_archive/langsmith/claude_advanced.yaml`
> # Both: Workflow rules in CLAUDE.md AND skill hints (reinforcement)

### 14. instance: Skill packaging is varied as well: 30 fine-grained skills versus 10 merged ones over the same material, and language-suffixed skill names (`-py`/`-ts`) to see if names steer the agent to the right variant (unmeasured)
file: `treatments/oss_merged/base.yaml`
> # OSS Merged base treatment - consolidated skills (10 merged from 30 split)
file: `treatments/_archive/langsmith/language.yaml`
> # Tests whether separate skill names (langsmith-*-py, langsmith-*-ts)
> # help Claude use the correct language variant.

### 15. technique: Each converted task ships an oracle that copies the known-good artifact into the workspace, so the verifier can be checked against a correct answer; the verifier collapses all checks into a binary reward of 1 or 0
file: `scripts/convert_task.py`
>     <out>/<task>/solution/solve.sh       # oracle: drop the known-good artifact in place
file: `scripts/convert_task.py`
> if [ "$status" -eq 0 ]; then
>   echo 1 > /logs/verifier/reward.txt
> else
>   echo 0 > /logs/verifier/reward.txt
> fi

### 16. technique: Validator harness guards against silently passing checks: a check that records neither pass nor fail is itself a failure; bug-fix tasks are checked by importing the agent module and inspecting live behaviour, not only source text
file: `scaffold/python/validation/runner.py`
> Each check function receives a TestRunner and must call runner.passed()
> or runner.failed() — returning without calling either is an error.
file: `scaffold/python/validation/runner.py`
>                 self._failed.append(f"{check_name}: check did not call passed() or failed()")
file: `tasks/oss-fix-lc-hitl/validation/test_hitl.py`
> These tests invoke the actual agent and check real behavior.

### 17. technique: Coding-agent sessions are traced by a hooks plugin on every lifecycle event (prompt submit, pre/post tool use, stop, stop failure, subagent stop, pre/post compact, session end), with a parent-run handle passed in by env var so each trial nests under its experiment run
file: `scaffold/plugins/langsmith-tracing/hooks/hooks.json`
>   "description": "LangSmith tracing hooks — traces Claude Code sessions, tool calls, and subagents to LangSmith",
file: `scaffold/plugins/langsmith-tracing/hooks/hooks.json`
>     "PreCompact": [
file: `scripts/patch_harbor.py`
>   Fix #7: nest the claude-code granular trace under the experiment run. Claude
>           Code does not auto-trace, so this delivers the LangSmith tracing plugin
>           into the container (upload_dir + --plugin-dir), forces the plugin's
>           master switch on, and bridges the per-trial parent handle as
>           CC_LANGSMITH_PARENT_DOTTED_ORDER.
