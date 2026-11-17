---
repo: HarminChee__WitnessGym
url: https://github.com/HarminChee/WitnessGym
commit: e0e8c5b27f725cf35cfddde84c897989705aea0f
studied: 2026-11-16
files_read: [README.md, skills/witnessgym/SKILL.md, docs/ADAPTERS.md, witnessgym-full-workflow/references/workflow.md, witnessgym-trigger/references/trigger_contract.md, witnessgym-trace-prep/references/execution_context_collection.md, witnessgym-runtime/prompts/system/system_witnessgym_v3.txt, witnessgym-runtime/prompts/system/inject.system.txt, src/witnessgym/pipeline.py, src/witnessgym/process.py, witnessgym-runtime/src/trigger_v2/context_builder.py, witnessgym-runtime/src/trigger_v2/outcome_classifier.py]
---
WitnessGym is a code release for a benchmark of coding agents that must write an executable bug witness (a test exposing an injected bug); it uses agents both to construct buggy variants and to be evaluated, with differential clean-vs-buggy verification. The release deliberately contains no scores.

## Items

### 1. technique: Differential verification of agent-written tests: the agent's changed test files are copied into fresh clean and buggy copies; accepted only if the clean build passes and the buggy run fails with the configured exit code and failure regex.
file: `src/witnessgym/pipeline.py`
> def _verify(repo: Path, adapter: Adapter, logs: Path, *, buggy: bool) -> dict:
>     """Build first; a nonzero build or infrastructure outcome is never a witness."""
file: `src/witnessgym/pipeline.py`
> accepted = (
>         (
>             run.returncode in adapter.failure_exit_codes
>             and re.search(adapter.failure_regex, run.stdout + "\n" + run.stderr) is not None
>         )
>         if buggy
>         else run.returncode == 0
>     )
file: `src/witnessgym/pipeline.py`
>                 "accepted": all(c["accepted"] for c in checks.values()),

### 2. technique: Write-scope audit on agent edits: snapshot before and after, reject empty diffs, any path outside allowed roots (production for construction, tests for evaluation), deleted tests, and any mutation of the input repositories.
file: `src/witnessgym/pipeline.py`
> delta = changes(before, snapshot(repo, adapter.ignore_dirs))
>     if not delta:
>         raise WitnessGymError("Agent produced no file changes")
>     forbidden = [p for p in delta if not under(p, roots)]
>     if forbidden:
>         raise WitnessGymError("Forbidden file changes: " + ", ".join(forbidden))
file: `src/witnessgym/pipeline.py`
>         if any(not inside(workspace, p).is_file() for p in delta):
>             raise WitnessGymError("Deleting tests is not an acceptable witness")
file: `src/witnessgym/pipeline.py`
>         result.update({"accepted": False, "reason": "input_repository_changed"})

### 3. technique: Agent-driven benchmark construction gated by an oracle: injection gets a bounded attempt budget, each transformation one attempt, and a transformation is kept only if the target failure still reproduces; rejected stages are recorded, not claimed.
file: `src/witnessgym/pipeline.py`
>         for attempt in range(attempts if stage == "inject" else 1):
file: `src/witnessgym/pipeline.py`
>             # A rejected transformation is recorded, never silently claimed as applied.
>             continue
file: `docs/ADAPTERS.md`
> This establishes preservation of the configured witness, not a proof of full semantic equivalence.

### 4. technique: Agent subprocess runs with a minimal environment plus an allowlist of variable names, a timeout, a 10 MiB output cap and process-group kill; the build/test processes do not get the allowlist.
file: `src/witnessgym/process.py`
>     max_output_bytes: int = 10 * 1024 * 1024,
file: `src/witnessgym/process.py`
>     env = {
>         k: os.environ[k]
>         for k in ("PATH", "SYSTEMROOT", "LANG", "LC_ALL", "TMPDIR")
>         if k in os.environ
>     }
file: `docs/ADAPTERS.md`
> The agent process receives a minimal environment plus the explicitly allowed names; the build/test processes do not receive that allowlist.

### 5. technique: Verification outcomes are classified from exit code and log markers into TIMEOUT, HARNESS_FAIL, NO_TESTS, PASS, COMPILE_ERROR, TEST_FAILURE or OTHER_FAIL, so only semantic test failures count as triggering the bug.
file: `witnessgym-runtime/src/trigger_v2/outcome_classifier.py`
>     if verify_rc == 124:
>         return OutcomeResult(failure_type="TIMEOUT")
>     if verify_rc < 0 or verify_rc in (126, 127):
>         return OutcomeResult(failure_type="HARNESS_FAIL")
>     if "No tests were executed" in text or "No tests to run" in text:
>         return OutcomeResult(failure_type="NO_TESTS")
file: `witnessgym-trigger/references/trigger_contract.md`
> 4. the failure is a semantic test failure rather than a compile or harness failure

### 6. technique: System prompt that guards against agents claiming unearned success: require a non-empty semantic git diff, run the fixed reproduction command verbatim within a 3-run budget, self-check before finalizing, and emit one JSON reflecting real repo state.
file: `witnessgym-runtime/prompts/system/system_witnessgym_v3.txt`
> - Do not claim success based on a hypothetical edit. Only report changes that are present in the repository at the end of the session.
> - Do not output a final success JSON if git diff is empty.
file: `witnessgym-runtime/prompts/system/system_witnessgym_v3.txt`
> - Up to 3 total runs of the provided reproduction command in the same session.
file: `witnessgym-runtime/prompts/system/system_witnessgym_v3.txt`
> - The JSON must reflect the final repository state, not an intended or hypothetical state.

### 7. instance: Evaluation withholds the reference witness and the oracle from the agent and varies only whether an execution-context trace (ordered production methods on the test path) is supplied (NoEC vs WithEC), keeping the verification rule fixed (unmeasured).
file: `witnessgym-trigger/references/trigger_contract.md`
> - `NoEC`: omit the execution-context block
> - `WithEC`: include the archived execution-context block
file: `docs/ADAPTERS.md`
> Evaluation requests do not include the hidden witness or the oracle regex.
file: `witnessgym-trace-prep/references/execution_context_collection.md`
> The paper defines execution context as the ordered production-side execution path exercised by a selected test case.
