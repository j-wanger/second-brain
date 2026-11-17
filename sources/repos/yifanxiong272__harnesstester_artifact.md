---
repo: yifanxiong272__harnesstester_artifact
url: https://github.com/yifanxiong272/harnesstester_artifact
commit: 7e67e59b8d79145527b2483dcc24f230b343a892
studied: 2026-11-16
files_read: [README.md, src/llm_dependent/README.md, src/augment/README.md, src/probe/README.md, src/collect_coverage/README.md, src/llm_dependent/python/source_rules.py, src/llm_dependent/python/flow/analysis.py, src/llm_dependent/python/flow/payload.py, src/augment/python/templates/frozen_coverage_segment_prompt.md, src/augment/python/run/validate.py, src/probe/python/prompt/templates/target_probe_plan_prompt.md, src/probe/python/prompt/templates/target_probe_minimize_prompt.md, src/probe/python/run/candidate.py]
---
Research artifact for testing the "LLM-dependent harness" of agent projects (aider, OpenHands, SWE-agent, etc.): static analysis finds the code that builds LLM requests and consumes responses, then LLM-driven test generation raises its coverage (Augment) or hunts bugs (Probe). The paper's dataset/results directories are not in this checkout, so no measured results.

## Items

### 1. idea: An agent's LLM-dependent harness (code that builds model payloads and handles responses) is a distinct, under-tested surface; locate it by tracing data and control dependence from LLM call sites, then target tests at it.
file: `src/llm_dependent/python/source_rules.py`
> """Provider-name and endpoint rules for Python LLM source detection.
>
> Named SDK calls and constructors use recognized module prefixes and exact API
> suffixes. HTTP sources use the provider host and path rules below.
> """
file: `src/llm_dependent/python/flow/payload.py`
>         "extractor": "source_rooted_cross_function_return_flow",
>         "fixed_point": {

### 2. technique: Bug-hunting test plans must name one oracle family per probe, ground the invariant in visible code rather than current output, skip families already exercised by prior attempts, and may return an empty plan with an exhausted reason.
file: `src/probe/python/prompt/templates/target_probe_plan_prompt.md`
> - The current target output is reachability evidence, not an oracle.
> - Ground `supporting_evidence` in prompt-visible code, public tests/contracts,
>   or stable language/API semantics. Do not guess a contract from a name.
file: `src/probe/python/prompt/templates/target_probe_plan_prompt.md`
> - Keep each `oracle_family` to one semantic property. Do not repeat a prior
>   family merely with different literals, mocks, or stronger assertions.
file: `src/probe/python/prompt/templates/target_probe_plan_prompt.md`
> - If no defensible untried family remains, return an empty plan with a concrete
>   `exhausted_reason`.

### 3. technique: Information hiding for the test generator: the plan prompt bars issue/PR text, diffs, labels and comparison source, and the minimizer may only delete statements from a failing test, never rewrite oracles or mocks.
file: `src/probe/python/prompt/templates/target_probe_plan_prompt.md`
> already selected. Use only the target-revision packet and prior-attempt summaries.
> Do not use or infer issue/PR text, commit messages, diffs, comparison source,
> benchmark labels, official triggering tests, validation feedback, live model
file: `src/probe/python/prompt/templates/target_probe_minimize_prompt.md`
> Delete existing statements only and preserve order. Do not add or rewrite
> imports, decorators, fixtures, mocks, helpers, inputs, target calls, or the
> primary oracle. Repeat the compact asset fields exactly; only `asset_id` and

### 4. technique: Paired-revision validation: a generated test counts as a reveal candidate only if it fails on the buggy revision and passes on the fixed one; otherwise it is marked fixed_failed.
file: `src/probe/python/run/candidate.py`
>     raw_reveal = (
>         is_buggy_non_pass(state.buggy["summary"])
>         and validation_status(fixed_summary) == "passed"
>     )
file: `src/probe/python/run/candidate.py`
>         "status": "reveal_candidate" if raw_reveal else "fixed_failed",

### 5. technique: Coverage-guided LLM test generation: each round the prompt carries the exact still-uncovered lines and branches, and each generated test is run alone and kept only if it passes, with failure output truncated to the last 20_000 characters.
file: `src/augment/python/templates/frozen_coverage_segment_prompt.md`
> The packet contains ordinary coverage facts only. `round_missing_lines` and `round_missing_branches` are the exact segment gaps still uncovered at the start of this round. ${value_guidance}Cover line and branch gaps with observable assertions.
file: `src/augment/python/run/validate.py`
>         if result.get("exit_code") == 0:
>             accepted.append(nodeid)
>         else:
>             output = str(result.pop("output", ""))
>             if output:
>                 result["failure_output"] = output[-20_000:]
