---
repo: zhu-zhu-ding__CodeSpec
url: https://github.com/zhu-zhu-ding/CodeSpec
commit: 4253ea801bf4e22b2c2d834f9a8a37eda991c96e
studied: 2026-11-16
files_read: [README.md, codespec/orchestrator.py, codespec/stages.py, codespec/prompts.py, codespec/static_analysis.py]
---
A specification-driven software-engineering agent built on mini-swe-agent: three sequential agents write an executable architecture spec, then behavior tests, then the implementation that must pass both.

## Items

### 1. technique: Split coding into spec-then-test-then-implement agents; the first two write executable scripts that become the implementation agent's oracle, and the implementer may not submit while any of them fails.
file: `README.md`
> 1. `arch_spec_agent` inspects the task and repository, then generates an
>    executable architecture specification.
> 2. `behavior_spec_agent` generates P2P task-reproduction tests and F2P
>    critical-path tests from the task and architecture specification.
> 3. `implementation_agent` modifies the target repository and iterates until
>    the generated specifications pass.
file: `codespec/prompts.py`
> The architecture spec and generated tests
> are executable feedback tools. Run them after making changes and use their
> feedback to repair the code until they pass before submitting. Submission is
> forbidden while any generated constraint/test fails.

### 2. technique: Output artifacts are pre-seeded with placeholder text; a stage that "submits" while its artifact is empty or still holds a placeholder is downgraded to InvalidArtifacts and the pipeline stops.
file: `codespec/orchestrator.py`
> if exit_status == "Submitted":
>             missing = self._invalid_stage_artifacts(stage)
>             if missing:
>                 exit_status = "InvalidArtifacts"
file: `codespec/orchestrator.py`
> if not content.strip() or any(marker in content for marker in placeholders):
>                 invalid.append(str(path))

### 3. technique: Before the first agent runs, pyflakes is run on task-relevant files found by grepping interface symbols from the task; the issues are injected into the spec prompt and each must become a failing obligation.
file: `codespec/static_analysis.py`
> interfaces = _extract_interfaces(task)
>     if interfaces:
>         files = _static_analysis_scope(repo_path, interfaces)
>         file_issues = _check_static_files(repo_path, files)
file: `codespec/prompts.py`
> Infer one path for each distinct behavior, not one path per symbol. Include a
> failing obligation for every static issue.

### 4. instance: Generated checks must exercise real behavior along a caller-to-result chain, never pass on symbol existence or import success, and must cite repository evidence actually read. (unmeasured)
file: `codespec/prompts.py`
> Only satisfied behavior may print `PASS`. Missing symbols/imports, source text
> matches, or "path identified" must never pass.
file: `codespec/prompts.py`
> - Never use symbol existence, import success, or a mock-only call as the sole
>   assertion for a key chain.

### 5. instance: The implementer is told not to weaken the generated tests and that passing them does not prove correctness; this guard is prompt-only, the code does not check the test files for edits. (unmeasured)
file: `codespec/prompts.py`
> Do not edit or weaken the generated constraint/test
>    scripts.
file: `codespec/prompts.py`
> Passing generated scripts is not proof that a public protocol was preserved

### 6. technique: Per-stage step and cost caps (200 steps for spec stages, 300 for implementation, cost limit 3.0) with temperature 0.2, plus an ablation switch that drops the behavior-test stage.
file: `codespec/orchestrator.py`
>     step_limit: int = 200
>     implementation_step_limit: int = 300
>     cost_limit: float = 3.0
file: `codespec/orchestrator.py`
>         model_kwargs["temperature"] = 0.2
file: `codespec/orchestrator.py`
>         if self.config.ablation != "without_generated_tests":
>             stages_to_run.append(BEHAVIOR_SPEC_AGENT)
