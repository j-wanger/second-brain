---
repo: MITIBM-FastCoder__PerfAgent
url: https://github.com/MITIBM-FastCoder/PerfAgent
commit: 30ce00441eae38cbabc8704f504689b3b9a6488c
studied: 2026-11-16
files_read: [README.md, TODO.md, configs/gso.yaml, src/perfagent/agent.py, src/perfagent/pytest_cmd.py, src/perfagent/assets/gso/workloads/numpy__numpy-09db9c7/perf_script.py]
---
Harness that wraps mini-swe-agent with a profiler, a loop controller that intercepts the agent's STOP, and selective test validation, for repository-level performance optimization on GSO and SWE-fficiency.

## Items

### 1. finding: With GPT-5.1, PerfAgent raised hack-adjusted Opt@1 from 19.6% (OpenHands) to 41.2% on GSO and from 26% to 74% on SWE-fficiency-Lite; Codex scored 17.7 and 39.
file: `README.md`
> **On two challenging optimization benchmarks, GSO and SWE-fficiency-Lite, PerfAgent more than doubles the rate of expert-matching patches over OpenHands with GPT-5.1, improving from 19.6% to 41.2% on GSO and from 26% to 74% on SWE-fficiency-Lite.**
file: `README.md`
> | Codex | 89.2 | 48.0 | 18.6 | 17.7 |
file: `README.md`
> | Codex | 80 | 59 | 39 | 39 |
file: `README.md`
> Controller settings: `theta = 5` loop iterations, `$5` max cost per task, `200` step limit.
limits: GPT-5.1 only in the tables; GSO 102 tasks, SWE-fficiency-Lite a 100-task random subset; "Timing results are hardware-sensitive and there can be some small variance between different evaluation runs"; no trial count stated.

### 2. finding: Reporting only the first timed run, not the average over the profiling loop, cut flagged reward hacks from 18 to 3 in one ablation, by removing the payoff for caching across iterations.
file: `README.md`
> From the script, it's important to note that the reported timing is the *first* run only, not an average over the profiling loop's repeated executions. This is meant to discourage the agent from caching results across timing iterations, which would lower the average runtime. In one ablation, this change dropped flagged reward hacks from 18 to 3.
file: `src/perfagent/assets/gso/workloads/numpy__numpy-09db9c7/perf_script.py`
> _first_time = _t1 - _t0
limits: single ablation; model and benchmark of the ablation not stated.

### 3. technique: Intercept the agent's submit: rebuild, run tests, re-profile and report measured speedup and new hotspots, then let it continue for up to 5 attempts; keep every validated attempt and output the fastest.
file: `src/perfagent/agent.py`
> max_attempts: int = 5
file: `src/perfagent/agent.py`
> profiler_report = self._run_profiler(reference=False)
> self.logger.info("Obtained profiler report")  # set log level to debug to see
> self.logger.info(profiler_report)
> self.add_messages(self.model.format_message(role="user", content=profiler_report))
file: `README.md`
> 4. Intercept STOP: when the agent tries to end the run, the harness catches it instead of exiting.

### 4. technique: A resubmitted diff byte-identical to an already-measured attempt is rejected without consuming an attempt; a second identical submission right after the rejection ends the run.
file: `src/perfagent/agent.py`
> if rejected_last_submission:
> # Re-submitted with no action in between, right after being told it was a
> # duplicate. The model has signalled it is done; end the run.
file: `configs/gso.yaml`
> This submission did not consume one of your optimization attempts. Make a materially different change before submitting again. If you have exhausted your ideas, submit again without making any changes to end the run.

### 5. technique: Raw py-spy profile JSON is summarized by a separate tool-less LLM call before entering the agent's context; summary cost is added to the run's budget.
file: `src/perfagent/agent.py`
> """Make a call to LLM to summarize profiler output. Pass in tools=[] to prevent the model from emitting tool calls."""
file: `src/perfagent/agent.py`
> response = self.summary_model.query(messages, tools=[])
> self.cost += response.get("extra", {}).get("cost", 0.0)

### 6. technique: Feedback text branches on measured speedup: below 1.0 restore best state and diagnose; below 1.2 suspect the changed code is never reached and switch strategy; otherwise continue.
file: `configs/gso.yaml`
> {% if speedup < 1.0 -%}
> This patch measures as a regression.
file: `configs/gso.yaml`
> {%- elif speedup < 1.2 -%}
> This patch provides little or no meaningful improvement.
> A near-no-op result often means your changed code is never reached on this workload — verify that first (a quick probe or counter suffices).

### 7. technique: Command outputs of 10000 chars or more are replaced by the first 5000 and last 5000 chars, an elided-character count, and advice to use head, grep or redirect to a file.
file: `configs/gso.yaml`
> {% if output.output | length < 10000 -%}
file: `configs/gso.yaml`
> {%- set elided_chars = output.output | length - 10000 -%}
> <output_head>
> {{ output.output[:5000] }}
> </output_head>

### 8. technique: Selective validation: the per-patch test script runs pytest with testmon force-select so only tests whose coverage overlaps the change run; failures go back to the agent.
file: `src/perfagent/pytest_cmd.py`
> pytest_args.extend(["--testmon", "--testmon-forceselect"])
file: `README.md`
> [pytest-testmon](https://github.com/tarpas/pytest-testmon) runs only the tests whose coverage overlaps the agent's changes. A failing test is returned to the agent as feedback.

### 9. instance: A structured str_replace_editor tool was added for Kimi-K2 because it struggled to edit files through bash alone (unmeasured).
file: `README.md`
> In the paper, when evaluating Kimi-K2, we added the OpenHands-style `str_replace_editor` tool (`view`, `create`, `str_replace`, `insert`, `undo_edit`), because we found that Kimi-K2 struggled with editing files through bash.
