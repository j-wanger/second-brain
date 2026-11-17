---
repo: OpenHands__benchmarks
url: https://github.com/OpenHands/benchmarks
commit: 542cb71c860c11d6a70238a1dd4b4ac7a3e0d4d2
studied: 2026-11-16
files_read: [README.md, AGENTS.md, extras/miniswe-context-model/README.md, extras/miniswe-context-model/src/openhands_miniswe_context_model/history.py, extras/miniswe-context-model/src/openhands_miniswe_context_model/model.py, benchmarks/utils/iterative.py, benchmarks/utils/critics.py, benchmarks/utils/failure_classifier.py, benchmarks/utils/fake_user_response.py, benchmarks/utils/evaluation.py, benchmarks/programbench/README.md, benchmarks/programbench/hooks/check_reference_diffs.sh, benchmarks/skillsbench/README.md, benchmarks/skillsbench/run_infer.py]
---
Evaluation harness that runs OpenHands SDK agents against many agent benchmarks (SWE-Bench variants, GAIA, ProgramBench, SkillsBench, Terminal-Bench and others) in Docker or remote containers, with retry, critic-driven re-attempts and cost reporting.

## Items

### 1. technique: A Stop hook blocks the agent's finish until its rebuilt binary matches the reference binary's output on deterministic probes, feeding the diff back as a message; only exit code 2 counts as a block.
file: `benchmarks/programbench/hooks/check_reference_diffs.sh`
> # Stop hook: refuse to let the agent finish if its binary's output on a
> # small set of deterministic probes does not match the reference binary's
> # output byte-for-byte.
file: `benchmarks/programbench/hooks/check_reference_diffs.sh`
> #   exit 2  -> block the stop, print feedback to stderr (the SDK
> #              injects it as an environment MessageEvent and resumes
> #              the conversation)

### 2. finding: The earlier gold-test Stop hook silently failed open on every run because the gold binary path it compared against was never populated, turning verification into a pass-through.
file: `benchmarks/programbench/hooks/check_reference_diffs.sh`
> # The previous gold-vs-agent test-comparison hook expected a stashed gold
> # binary at `/opt/programbench-stashed-executable-do-not-modify`. That
> # path was never populated at cleanroom build time (the upstream task
> # images don't ship a stashed gold), so the old hook hit its fail-open
> # clause on every run — `gold binary missing; cannot compare; allowing
> # stop` — turning the heavy comparison hook into a pass-through.
limits: none stated

### 3. finding: Bucketing 352 residual ProgramBench failures showed 68% were reachable by widening the verification hook's probe set (invalid flags, subcommand help and validation probes).
file: `AGENTS.md`
> top-level `--help` and `-h`. Bucketing R22's residual 352 failures showed
>   68% are reachable by expanding the probe set. v2 adds:
limits: none stated; internal retry runs (R22), not a published evaluation

### 4. finding: A prominent Step-0 prompt instruction to move the reference binary aside before building was followed by Sonnet 4.5 in 3 of 3 smoke instances.
file: `AGENTS.md`
> Approach (1) is robust to agent behaviour; approach (2) keeps the hook simple
>   but depends on agent compliance. **Retry-22 shipped approach (2)** with a
>   Step-0 prominent block at the top of `prompts/default.j2`; Sonnet 4.5
>   complied 3-for-3 on the smoke set.
limits: 3 smoke-set instances, one model (Sonnet 4.5); authors note the prompt route depends on agent compliance

### 5. technique: Context bounding keeps the first 2 messages, groups each assistant tool call with its tool results as one atomic unit, drops oldest units past a 500,000-char budget while keeping at least 8 recent units, and inserts an elision notice.
file: `extras/miniswe-context-model/src/openhands_miniswe_context_model/history.py`
> def bound_message_history(
>     messages: Sequence[dict[str, Any]],
>     *,
>     max_chars: int,
>     preserve_first: int = 2,
>     min_recent_units: int = 8,
> ) -> list[dict[str, Any]]:
>     """Drop the oldest complete turns when serialized history exceeds a budget.
> 
>     The initial system/task messages are always retained. Assistant tool calls and
>     their tool results are grouped into atomic units, so trimming never leaves an
>     orphaned tool response in the request sent to the model.
>     """
file: `extras/miniswe-context-model/src/openhands_miniswe_context_model/history.py`
> ELISION_NOTICE = (
>     "[Earlier assistant and tool interactions were omitted to stay within the "
>     "model context window. Their effects remain in the current workspace.]"
> )
file: `extras/miniswe-context-model/README.md`
> The `model.max_history_chars` config field defaults to 500,000 characters and can
> be overridden by the benchmark's agent configuration.

### 6. technique: Iterative evaluation reruns only instances a cheap critic (finished plus non-empty patch) marks failed, raises temperature from 0.0 to 0.1 on retries, and keeps per instance the best attempt ranked critic-success > non-error > error.
file: `benchmarks/utils/evaluation.py`
>             # Adjust temperature for retries (deterministic -> non-deterministic)
>             original_temperature = self.metadata.llm.temperature
>             if attempt > 1 and original_temperature == 0.0:
>                 logger.info("Adjusting temperature from 0.0 to 0.1 for retry attempt")
>                 self.metadata.llm.temperature = 0.1
file: `benchmarks/utils/iterative.py`
>     Ranks:
>     - 2: critic-successful (best)
>     - 1: non-error/critic-fail
>     - 0: error (worst)
file: `benchmarks/utils/critics.py`
>             "'finish_with_patch' - Requires both AgentFinishAction and non-empty git patch, "

### 7. technique: Infrastructure retries classify the exception chain by regex; only resource-type failures (OOM, image pull, scheduling) double the container resource factor (base * 2^n, capped), and unknown errors default to resource.
file: `benchmarks/utils/failure_classifier.py`
> The retry loop in evaluation.py retries on *any* exception.  Previously every
> retry also doubled the ``resource_factor`` (CPU / memory multiplier) under the
> assumption that the failure was resource-related.  In practice many failures
> are protocol / model / session errors where more resources won't help.
file: `benchmarks/utils/failure_classifier.py`
>     # Default: treat unknown failures as potentially resource-related so we
>     # don't silently suppress escalation for genuinely new failure modes.
>     return FailureCategory.RESOURCE
file: `benchmarks/utils/evaluation.py`
>         factor = self.metadata.base_resource_factor * (2**runtime_failure_count)
>         return min(factor, self.metadata.max_resource_factor)

### 8. technique: In unattended runs, when the agent messages the user instead of acting, a scripted user reply tells it to continue and never ask for help; after 2 such replies it is told it may give up via the finish tool.
file: `benchmarks/utils/fake_user_response.py`
>         "IMPORTANT: YOU SHOULD NEVER ASK FOR HUMAN HELP.\n"
file: `benchmarks/utils/fake_user_response.py`
>         if len(user_msgs) >= 2:
>             # Let the agent know it can give up after multiple attempts
>             return (
>                 msg
>                 + 'If you want to give up, use the "finish" tool to finish the interaction.\n'
>             )

### 9. technique: Skills are made available to any agent framework by copying the task's skills directory to each framework's standard skill lookup path in the task image, with the flag recorded in run metadata.
file: `benchmarks/skillsbench/run_infer.py`
> COPY skills /root/.codex/skills
file: `benchmarks/skillsbench/README.md`
> This makes any skills bundled in the task's `environment/skills/` directory available to the agent at the standard skill lookup paths for each supported agent framework.

### 10. instance: Offline isolation for ProgramBench is not enforced by the sandbox; the harness relies on the system prompt and cleanroom image and labels results engineering-grade rather than leaderboard-faithful (unmeasured).
file: `benchmarks/programbench/README.md`
>   the container on the default Docker bridge. Strict in-container
>   egress filtering (iptables in an init step with `CAP_NET_ADMIN`) is
>   tracked as follow-up work in `AGENTS.md`. The `--allow-network` flag
>   is reserved so that future strict-offline runs are distinguishable in
>   metadata. **Until that lands, treat results as engineering-grade, not
>   leaderboard-faithful.**
