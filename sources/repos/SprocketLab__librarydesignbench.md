---
repo: SprocketLab__librarydesignbench
url: https://github.com/SprocketLab/librarydesignbench
commit: 905bb62859cf5ae340562bf4bde6abfa1b9f5a41
studied: 2026-11-16
files_read: [README.md, AGENTS.md, docs/results.md, docs/comparing-results.md, docs/runner.md, configs/experiments/official.yaml, configs/prompts/author_neuralese.md, configs/prompts/library_use_inst.md, configs/prompts/minimal.md, configs/prompts/no_library_inst.md, configs/mini_swe_template.yaml, configs/pricing.yaml, src/lib_design_bench/runs/outcomes.py, src/lib_design_bench/harbor/runner.py, src/lib_design_bench/harbor/agents.py, src/lib_design_bench/harbor/languages.py, src/lib_design_bench/models/task.py, src/lib_design_bench/metrics/AGENTS.md, src/lib_design_bench/metrics/costs.py, src/lib_design_bench/metrics/uncertainty.py, src/lib_design_bench/reports/results.py]
---
LibraryDesignBench: an author agent designs a library, then fresh implementor agents solve 242 problems with it, and the library is scored by how well and how tersely those agents build with it. The repo is the runner; no benchmark results are published in it.

## Items

### 1. idea: Judge an agent-built artifact (a library) by how well other fresh agents can use it, against a no-library floor and a production-library comparator, not by inspecting it.
file: `README.md`
> **Can agents design libraries for agents?** LibraryDesignBench (LDB) scores a
> library by how well other agents can build with it, across 242 expert-validated
> problems in 15 tasks and four languages.
file: `docs/results.md`
> How to compare: score every implementor on the same problems under `no-library` (floor), `existing` (comparator) and authored libraries. An authored library helps when its score beats the floor; it is competitive when it approaches the existing library. Compare like with like: same implementor, same problems.

### 2. technique: Trial score is pass_rate^2 times the mean of four static-metric ratios (reference / actual) each capped at 1.0, so passing dominates and only code shorter than the reference earns full simplicity.
file: `src/lib_design_bench/reports/results.py`
> def capped_simplicity(ratios: Mapping[str, float]) -> float:
>     """Return the score metrics' mean after capping each ratio at 1.0.
file: `docs/results.md`
> | `score` (= `reward`) | `pass_rate^2 x` mean of the four ratios each capped at 1.0; range 0..1 | higher |

### 3. technique: Resume classifies each trial slot: verifier failures regrade the saved workspace without rerunning the agent; timeouts with no model turn or a stalled network rerun; cost/turn-limit stops count as fair finished outcomes.
file: `src/lib_design_bench/runs/outcomes.py`
>     `finished` is an observable, fair outcome: a graded result with no
>     operational failure, a spent cost limit, or a timeout the agent spent
>     working. A limit is read from the trial's limit record or, when that names
>     none, from an exception in `AGENT_LIMIT_EXCEPTIONS`.
file: `src/lib_design_bench/runs/outcomes.py`
>     `rerun` is everything else, including a timeout that took no model turn or
>     idled on a dead provider network: an agent that never worked produced no
>     outcome to keep.
file: `src/lib_design_bench/runs/outcomes.py`
> CLAUDE_CODE_LIMIT_SUBTYPES = frozenset({"error_max_turns", "error_max_budget"})
> """Result subtypes that mean the agent stopped at a configured limit, not a fault."""

### 4. technique: A watchdog reads the agent log every 300 seconds and aborts with a retryable error when the last 10 lines show only "waiting for network", instead of idling to the agent timeout.
file: `src/lib_design_bench/harbor/agents.py`
> STALL_POLL_SEC = 300.0
> """How often the adapter reads the agent log for a provider network stall."""
file: `src/lib_design_bench/runs/outcomes.py`
> STALL_WINDOW_LINES = 10
> """How many trailing log lines must show no progress to call the agent stalled."""
file: `src/lib_design_bench/harbor/agents.py`
>         only visible in the log it streams. Polling that log lets the trial
>         fail with a retryable error instead of idling to the agent timeout.

### 5. technique: Retry only infrastructure and provider errors (rate limit, overload, 5xx, connection, stall), max 3 retries with waits of 60s, 120s, 240s sized to outlast rate-limit windows; other exceptions are not retried.
file: `src/lib_design_bench/harbor/runner.py`
> RETRY_CONFIG = RetryConfig(
>     max_retries=3,
>     # Waits outlast a provider's rate-limit window: 60s, 120s, 240s.
>     min_wait_sec=60,
>     wait_multiplier=2,
>     max_wait_sec=300,

### 6. technique: Prevent condition contamination in agent evals: the authored library is bind-mounted read-only, and a healthcheck fails the environment if any comparator production library is importable in non-comparator arms.
file: `src/lib_design_bench/harbor/agents.py`
>                 f"mount --bind {LIBRARY_INSTALL} {LIBRARY_INSTALL} "
>                 f"&& mount -o remount,bind,ro {LIBRARY_INSTALL}",
file: `src/lib_design_bench/harbor/languages.py`
>             "print('comparator leakage: '+', '.join(found), file=sys.stderr) if found else None; "

### 7. technique: Agent cost is repriced from retained token counts at list prices (uncached input, output, cache read) so provider discounts and promotions do not skew cross-arm comparisons; reported cost is kept alongside.
file: `configs/pricing.yaml`
> # List prices only: standardization exists to take provider discounts and
> # launch promotions out of cross-arm comparisons.
file: `src/lib_design_bench/metrics/AGENTS.md`
> - `costs.py` owns pricing rates (`CostRates`, `ModelPricing` YAML, `ImplementorPricing`) and repricing a trial's `UsageReport` from retained token counts, keeping the reported cost alongside the standardized one.

### 8. technique: Benchmark score is a stratified mean (task = fixed stratum, one library run = replicate, tasks weighted equally); its CI covers reruns of this fixed benchmark only, not new tasks.
file: `src/lib_design_bench/metrics/uncertainty.py`
> `stratified_mean` owns the benchmark score estimator. It treats a task as a
> fixed stratum and one independently executed library condition as a replicate:
> all problem-by-implementor cells first average within a library run, library
> runs average within a task, and task means average equally.

### 9. idea: Design APIs for agent consumers, not humans: one call per intent, defaults matching the common case, edge cases inside the call, and dense examples over prose.
file: `configs/prompts/author_neuralese.md`
> - One verb per intent that carries the whole task: parse this document, resolve these references, render that report. A model states its intent in one line and wants one call that matches it.
file: `configs/prompts/author_neuralese.md`
> - Dense examples over prose. A model finds the example nearest its task and copies it; it reads reference docs only when no example fits.

### 10. instance: The author prompt validates the library by handing fresh subagents only the task text and README, with no design memory, and fixing the library wherever their program diverges from the sketch (unmeasured).
file: `configs/prompts/author_neuralese.md`
> 4. **Ask the agents.** If you can spawn subagents, do it: for each sketch, hand a subagent only the downstream task text plus the library as installed and its README, with no memory of your design, and have it write the program. Where its program is longer than the sketch, guesses a name wrong, or has to read reference docs, fix the library, then ask again.

### 11. instance: The no-library arm must use a different prompt than the library arms, a confound the docs say to report alongside scores (unmeasured).
file: `docs/comparing-results.md`
> library. This necessary prompt difference should be reported alongside scores.
