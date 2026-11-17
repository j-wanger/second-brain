---
repo: commit-0__commit0
url: https://github.com/commit-0/commit0
commit: 1123db33219ee1bfcc735304cb4308663e329aeb
studied: 2026-11-16
files_read: [README.md, docs/index.md, docs/agent.md, docs/baseline.md, agent/README.md, agent/agents.py, agent/agent_utils.py, agent/run_agent_no_rich.py, agent/cli.py, commit0/harness/evaluate.py, commit0/harness/execution_context.py]
---
Commit0 is a coding-agent benchmark and harness: an agent must reimplement Python libraries from function stubs (bodies replaced by `pass`) and is scored by the libraries' own unit tests run in isolated Docker or Modal containers; it ships an Aider-based baseline agent.

## Items

### 1. technique: Agent edits one stub file at a time in topological order of the import graph (cycles broken by dropping a node), so dependencies are implemented before the files that import them.
file: `agent/agent_utils.py`
> def ignore_cycles(graph: dict) -> list[str]:
>     """Ignore the cycles in the graph."""
>     ts = TopologicalSorter(graph)
>     try:
>         return list(ts.static_order())
>     except CycleError as e:
file: `agent/run_agent_no_rich.py`
>             for f in target_edit_files:
>                 if agent_config.add_import_module_to_context:
>                     dependencies = import_dependencies.get(f, [])
>                     message = update_message_with_dependencies(message, dependencies)

### 2. technique: Prompt is assembled from labelled sections (task, repo tree, test stubs, spec PDF text), each separately truncated to a character budget defaulting to 10000; imported modules' full source is appended for the target file.
file: `agent/agent_utils.py`
> PROMPT_HEADER = ">>> Here is the Task:\n"
> REFERENCE_HEADER = "\n\n>>> Here is the Reference for you to finish the task:\n"
> REPO_INFO_HEADER = "\n\n>>> Here is the Repository Information:\n"
> UNIT_TESTS_INFO_HEADER = "\n\n>>> Here are the Unit Tests Information:\n"
file: `agent/agent_utils.py`
>         unit_tests_info = unit_tests_info[: agent_config.max_unit_tests_info_length]
file: `README.md`
> | `--max-unit-tests-info-length` | int | Maximum length of the unit tests information to use. | `10000` |

### 3. technique: Context compression of code for the agent: test files and repo tree are given as regex-extracted function signatures (`def f(args) -> T: ...`) rather than full source.
file: `agent/agent_utils.py`
>         stubs.append(f"def {name}({args_str}){return_annotation}: ...")

### 4. technique: Test-feedback mode runs each test file first and only invokes the agent on the failure output, with Aider reflection capped at max_iteration (default 3).
file: `agent/agents.py`
>         coder.max_reflections = self.max_iteration
>         coder.stream = True
>
>         # Run the agent
>         if test_first:
>             test_errors = coder.commands.cmd_test(test_cmd)
>             if test_errors:
>                 coder.run(test_errors)
file: `README.md`
> | `--max-iteration` | int | Maximum number of agent iterations. | `3` |

### 5. technique: Files over 1500 lines are silently skipped as edit targets, a hard context limit that the docs flag as a known caveat.
file: `agent/agent_utils.py`
>             if len(content.splitlines()) > 1500:
>                 continue
file: `docs/agent.md`
> * Currently, agent will skip file with more than 1500 lines. See `agent/agent_utils.py#L199` for details.

### 6. instance: The default prompt tells the model its edits are applied by search/replace and that breaking stub formatting yields a score of 0, coupling prompt wording to the edit-application mechanism (unmeasured).
file: `agent/cli.py`
> When you generate code, you must maintain the original formatting of the function stubs (such as whitespaces), otherwise we will not able to search/replace blocks for code modifications, and therefore you will receive a score of 0 for your generated code.

### 7. technique: Per-commit eval trajectory: optionally runs the full test suite after every agent commit and records pass rates keyed by commit hash; final score is per-repo pass rate averaged across repos.
file: `agent/run_agent_no_rich.py`
>                 if agent_config.record_test_for_each_commit:
>                     current_commit = local_repo.head.commit.hexsha
>                     eval_results[current_commit] = run_eval_after_each_commit(
file: `commit0/harness/evaluate.py`
>         passed = (status["passed"] + status["xfail"]) / sum(status.values())

### 8. finding: Running the baseline over the full `all` split costs approximately $100 with Claude Sonnet 3.5.
file: `docs/agent.md`
> * Running a full `all` commit0 split costs approximately $100 with Claude Sonnet 3.5.
limits: approximate; single model; no run count or token breakdown stated; agent/README.md states the same $100 without naming a model.
