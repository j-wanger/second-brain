---
repo: microsoft__CABRA
url: https://github.com/microsoft/CABRA
commit: 68a3779044a1256da031c35b1927160e7c81eb0c
studied: 2026-11-16
files_read: [README.md, model/agents.py, model/prompt.py, analysis/tool_calls/prompts.py, analysis/tool_calls/labeling_core.py, analysis/score.py, analysis/Analysis.ipynb, analysis/sandbox_comparison.ipynb, experiments/function_traversal/config.yaml]
---
CABRA is a synthetic benchmark that generates code-editing tasks from function call graphs and scales them along isolated complexity axes, comparing standalone LLMs (whole-codebase-in, whole-codebase-out) with a tool-using coding agent (Copilot CLI) and classifying the agent's tool calls by intent.

## Items

### 1. finding: On 6,840 synthetic tasks (eight LLMs, six Copilot agent configurations), standalone LLM accuracy fell with complexity while tool-using agents stayed near perfect by offloading to tools like grep; agents degraded only on understanding-intensive merge tasks
file: `README.md`
> Across 6,840 tasks, we evaluate eight LLMs and six model configurations of the Copilot agent. Our results show that tools allow agents to solve many tasks that remain difficult for standalone LLMs, but understanding-intensive tasks still expose agent failures.
file: `README.md`
> - LLM accuracy generally falls as task complexity increases.
> - Coding agents remain nearly perfect on many tasks by offloading work to executable tools (e.g., `grep` to efficiently search codebases).
> - On larger tasks, agents spend more tokens reading and analyzing code, not simply making more edits.
> - Agents finally degrade on understanding-intensive tasks that require locating semantically divergent logic across programs:
limits: per-cell accuracies are only in figures and the paper, not in repo text (notebooks ship without outputs); synthetic tasks; README says "Model versions and hosting providers may differ from those used for the published results" and "Between running our original and sandboxed runs, the Copilot CLI changed how token counts are recorded".

### 2. idea: Diagnose coding-agent ability with synthetic tasks whose difficulty is scaled along one controlled axis at a time (propagation depth, distractor count, runtime steps, simultaneous constraints) rather than with a single aggregate benchmark score
file: `README.md`
> | **Function traversal** | Number of functions through which an edit must propagate |
> | **Function search** | Number of distractor functions in the codebase |
> | **Runtime resolution** | Number of runtime steps required to identify the edited branch |
> | **Instruction following** | Number of simultaneous editing constraints |

### 3. technique: Complexity sweeps are configured as buckets: the function-traversal experiment grows the edit DAG over 5, 10, 25, 50, 100, 200 nodes while the code DAG stays at 25 (the inline comment states the reverse of the values)
file: `experiments/function_traversal/config.yaml`
> # Bucket sweeps. The main code DAG grows while the edit DAG stays fixed at 25.
> # Split code/edit node buckets require bucket_mode: single.
> bucket_mode: single
> buckets:
>   edit_num_nodes: [[5, 5], [10, 10], [25, 25], [50, 50], [100, 100], [200, 200]]
>   code_num_nodes: [[25, 25], [25, 25], [25, 25], [25, 25], [25, 25], [25, 25]]

### 4. technique: Agent trajectories are analyzed by having a small LLM (Qwen3-4B, GPT-4.1 fallback) classify each tool call's intent; code uses eight labels (read, search, understand, edit, test, summary, plan, other) where the README table lists six
file: `analysis/tool_calls/labeling_core.py`
> # tool call taxonomy (understand -> analyze)
> VALID_LABELS = (
>     "read",
>     "search",
>     "understand",
>     "edit",
>     "test",
>     "summary",
>     "plan",
>     "other",
> )
> DEFAULT_CLASSIFIER_MODEL = "Qwen/Qwen3-4B-Instruct-2507" # the sglang model
> DEFAULT_FALLBACK_MODEL = "openrouter/openai/gpt-4.1" # backup model if sglang model fails
file: `analysis/tool_calls/prompts.py`
> For generated files or scripts, classify their intended use rather than the mechanism
> used to create them. In CABRA tasks, edits to solution.py are Edit; auxiliary files
> created to validate the solution are Test.

### 5. technique: Each agent attempt runs in a fresh Docker container as a non-root user with all capabilities dropped, no-new-privileges, 32g memory, only the task dir mounted, a 600 s timeout, and one tool explicitly denied; the trace is copied out afterwards
file: `model/agents.py`
>             "--mount", f"type=bind,source={workdir.resolve()},target=/workspace",
>             "--workdir", "/workspace",
>             "--user", "10001:10001",
>             "--cap-drop", "ALL",
>             "--security-opt", "no-new-privileges",
>             "--memory", "32g",
file: `model/agents.py`
>             "--mode", "autopilot",
>             "--silent",
>             "--allow-all-tools",
>             "--excluded-tools=session_store_sql",
>             "--deny-tool=session_store_sql",
file: `model/agents.py`
>         timeout: int = 600,

### 6. instance: Scoring executes model-generated code on the host outside the agent sandbox; the repo flags evaluation itself as an isolation gap (unmeasured)
file: `README.md`
> > **Safety:** Scoring executes generated and model-produced Python code on the host, outside the Copilot Docker sandbox. Run generation and scoring only in a disposable, isolated environment without sensitive files or credentials.
