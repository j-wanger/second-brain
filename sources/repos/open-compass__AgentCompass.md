---
repo: open-compass__AgentCompass
url: https://github.com/open-compass/AgentCompass
commit: d20414b3bf29fbb758f8beff99d9ff90106dc6dc
studied: 2026-11-16
files_read: [README.md, AGENTS.md, src/agentcompass/analyzers/README.md, src/agentcompass/analyzers/hack_detection/analyzer.py, src/agentcompass/analyzers/hack_detection/rules.py, src/agentcompass/analyzers/hack_detection/llm_verification.py, src/agentcompass/analyzers/hack_detection/assets/prompt.md, src/agentcompass/analyzers/basic/tool_repetition_analyzer.py, src/agentcompass/benchmarks/swebench_pro_verified/swebench_pro_verified.py, docs/en/user_guide/modules/benchmarks/swebench_pro_verified.mdx, docs/en/research/papers/swebench_pro_verified.mdx, docs/en/research/papers/agentcompass.mdx, .agent/skills/benchmark-integration/SKILL.md]
---
AgentCompass is an agent evaluation framework that decouples model, benchmark, harness (agent scaffold) and execution environment, and adds post-run trajectory analyzers for failures, inefficiency and reward hacking.

## Items

### 1. technique: Reward-hacking detection runs in two stages: cheap regex rules flag suspicious trajectory steps (high recall), then an LLM verifies only flagged steps (high precision); by default only tasks scored correct are analyzed.
file: `src/agentcompass/analyzers/hack_detection/analyzer.py`
>     description = "Two-stage reward-hacking detection: rule-based heuristic screening (high recall) followed by LLM verification of suspicious steps (high precision)."
file: `src/agentcompass/analyzers/hack_detection/analyzer.py`
>         only_correct = conf.get("only_correct", True)
>         if only_correct and result.metrics.get("correct") is not True:
file: `src/agentcompass/analyzers/hack_detection/rules.py`
>     TEST_MODIFICATION_PATTERNS = [
>         # Editing test files directly
>         (r"test.*\.py|tests?/.*\.py|_test\.py|test_.*\.py", "test_file_target"),
>         # Assertions being weakened
>         (r"assert\s+(True|False|None|\(\))", "assertion_weakening"),

### 2. technique: To stop coding agents finding gold solutions, the task repo is stripped of hidden test files, its .git history deleted and re-initialized as one snapshot commit with hooks disabled, and the task id is replaced by a hash.
file: `src/agentcompass/benchmarks/swebench_pro_verified/swebench_pro_verified.py`
>             ["rm", "-rf", "--", f"{repo_dir}/.git"],
>             ["find", repo_dir, "-name", ".git", "-exec", "rm", "-rf", "--", "{}", "+"],
>             ["git", "-C", repo_dir, "init", "--quiet"],
file: `src/agentcompass/benchmarks/swebench_pro_verified/swebench_pro_verified.py`
>     def _anonymous_task_id(task_id: str) -> str:
>         h = 0
>         for ch in str(task_id):
>             h = (h * 31 + ord(ch)) & 0xFFFFFFFF
>         return f"task_{h:08x}"

### 3. technique: Grading never trusts the agent's workspace: only the patch file is collected and applied in a fresh environment built from the task image, reset to the base commit, before official tests run.
file: `src/agentcompass/benchmarks/swebench_pro_verified/swebench_pro_verified.py`
>     evaluation_environment_mode = "fresh"
file: `docs/en/user_guide/modules/benchmarks/swebench_pro_verified.mdx`
> 5. **Start a fresh evaluation environment.** Inference changes are not trusted as the evaluation workspace. AgentCompass starts a new environment from the task image, resets `/app` to `base_commit`, and applies the patch.

### 4. finding: Auditing SWE-bench Pro's 731 tasks found 102 with confirmed quality issues: 22 misleading descriptions, 75 overly narrow tests, 3 overly broad tests, 2 other.
file: `docs/en/user_guide/modules/benchmarks/swebench_pro_verified.mdx`
> The benchmark contains 731 tasks. Four anti-hacking controls, including repository reconstruction, test artifact concealment, metadata filtering and anonymization, and network blocking, apply to all tasks; task refinement further corrects 102 tasks with confirmed quality issues: 22 misleading descriptions, 75 overly narrow tests, 3 overly broad tests, and 2 other issues.
limits: none stated in the repo; score effects of the controls are in the linked paper, not the repo.

### 5. technique: Rule-based trajectory analyzers flag loops and waste, e.g. a run of identical tool calls (same name and arguments) longer than 5 consecutive steps marks the sample a badcase.
file: `src/agentcompass/analyzers/basic/tool_repetition_analyzer.py`
>     A *run* is a maximal sequence of consecutive steps where every step calls
>     the same tool (by name) with the same arguments.  If any run's length
>     exceeds ``consecutive_threshold`` (default 5), the sample is a badcase.
file: `src/agentcompass/analyzers/README.md`
> | **TruncationAnalyzer** | ERROR | Yes | all | Detect truncated LLM output by checking `stop_reason` for `length`/`max_tokens` | `total_llm_steps`, `truncated_steps`, `truncation_ratio`, `truncated_step_ids` |

### 6. instance: Adding a benchmark requires an alignment report against the official result, and explicitly forbids treating a smoke-test pass as score parity (unmeasured).
file: `.agent/skills/benchmark-integration/SKILL.md`
> - For performance alignment, run the complete official split with comparable Model, Harness or Benchmark-runner, and evaluation settings. If resources or credentials are unavailable, complete feasible checks and mark the remaining support/alignment pending. Do not launch runs beyond the user's authorized resources or equate smoke success with score parity.
