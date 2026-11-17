---
repo: langchain-ai__skills-benchmarks
url: https://github.com/langchain-ai/skills-benchmarks
commit: 9195f8c296f7076152cf5c698d6abd4f84853eb9
studied: 2026-11-16
files_read: [README.md, CLAUDE.md, CONTRIBUTING.md, treatments/common/control.yaml, treatments/common/main_skills.yaml, treatments/common/main_extras.yaml, treatments/langchain_concise/base.yaml, treatments/_archive/langchain_concise/noise.yaml, treatments/_archive/langchain_concise/claude.yaml, scaffold/python/validation/core.py, skillbench_harbor/treatments.py, skillbench_harbor/trajectory.py, skillbench_harbor/skill_render.py, scripts/sweep.py, skills/benchmarks/framework-selection/SKILL.md, tasks/lc-basic/validation/test_sql_agent.py, tasks/lc-framework-qa-agent/validation/test_qa_agent.py]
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
