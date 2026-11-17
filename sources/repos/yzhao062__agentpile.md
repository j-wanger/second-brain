---
repo: yzhao062__agentpile
url: https://github.com/yzhao062/agentpile
commit: c8095e2d96e83271f9acd7701ad20cbdca6b399f
studied: 2026-11-16
files_read: [README.md, src/agentpile/deps.py, src/agentpile/record.py, src/agentpile/formats/claude_code.py, src/agentpile/_capture.py, src/agentpile/_tables.py, src/agentpile/_show.py]
---
agentpile loads public agent-trajectory datasets, trace files (OTLP, OpenAI messages, Claude Code sessions) and live runs into one ATIF v1.7 record that keeps source labels and provenance, then exports to viewers, eval, training and analysis tools.

## Items

### 1. technique: Dependencies between agent steps are never stored as observed facts; they are derived on request by named, versioned rules (tool_call_id, full_context, last_writer, value_flow, ...), each edge tagged with rule and version, and a rule lacking data emits nothing.
file: `src/agentpile/deps.py`
> ``derive_deps(run, rules=[...])`` returns dependency entries
> ``{src, dst, rule, rule_version, resource}``, where ``src`` and ``dst`` are full
> record addresses and ``dst`` depends on ``src``. Every entry names the rule and
> version that produced it, so results from different rules, or from two versions
> of one rule, never mix silently. A rule that lacks the fields it needs produces
> no edge; it never guesses.

### 2. technique: Value-flow dependency inference: an id-like value (regex) appearing in a tool result links to any later call whose arguments contain it, recovering which earlier result each call reused.
file: `src/agentpile/deps.py`
> - ``value_flow_v1``: an id-like value in a result feeds the later calls whose arguments contain it.
file: `src/agentpile/deps.py`
> ID_LIKE = re.compile(r"^[A-Za-z]{0,4}[-_]?\d[\w\-]{2,}$")

### 3. technique: The trace record distinguishes a missing source value from null or empty string, and keeps everything the standard schema lacks (labels, permissions, dependencies) under a namespaced extension rather than inventing fields or steps.
file: `src/agentpile/record.py`
> A trajectory record is an ATIF v1.7 trajectory. Everything ATIF has no field for
> (source, labels, permissions, the actor of an interleaved step, dependencies)
> sits under ``extra["agentpile"]`` at the trajectory, step and call level. A
> config record (an MCP tool list, a CatchBench PRE row) has no execution steps,
> so it is stored as its own ``agentpile-config/0`` JSON instead of a trajectory
> with invented steps.
file: `src/agentpile/record.py`
>     """The source had no value at all, as opposed to null or an empty string."""

### 4. technique: Claude Code session JSONL is reconstructed into a trajectory: per-block assistant records merged by message.id, tool results paired by tool_use_id, compact boundaries kept as system steps, subagent files linked, and dropped keys listed in lost_fields.
file: `src/agentpile/formats/claude_code.py`
> - Claude Code writes one assistant record per content block. Records sharing a
>   ``message.id`` become one agent step, placed at the line of the message's
>   first record: text is the message, thinking ``reasoning_content``, tool uses
>   ``tool_calls`` (each call keeps its own record's line as its ``source_ref``),
file: `src/agentpile/formats/claude_code.py`
> - A ``system`` record with subtype ``compact_boundary`` or ``api_error`` becomes
>   a system step whose other fields go to ``source_fields``; other subtypes are
>   counted.
file: `src/agentpile/formats/claude_code.py`
>   apart from its ``agentId`` and ``runId``. ``source.lost_fields`` names the
>   keys left out.

### 5. instance: Failure labels from different datasets (Who&When blamed step, TRAIL error spans, MAST 14 failure modes) are kept beside the steps they target with their label source, so failure annotations can be compared in one table. (unmeasured)
file: `README.md`
> Who&When blames a step, TRAIL marks error spans, and MAST flags 14 failure modes per run. One table holds all three ([figure script](https://github.com/yzhao062/agentpile/blob/main/examples/compare_failures.py)).

### 6. instance: Synthetic timestamps are added only to order spans for sources that lack them, and the docs warn that viewer durations for such runs are not measurements. (unmeasured)
file: `README.md`
> A run whose source has no timestamps gets synthetic ones that only order its spans. The durations a viewer shows for such a run are therefore not runtime measurements.

### 7. technique: Live-run capture attaches an OTLP span processor on entry and restores the host's tracer state on exit, recording only runs of the named agents started while the capture is open.
file: `src/agentpile/_capture.py`
> Nothing here sets the global OpenTelemetry tracer provider. A capture adds
> what it needs on entry, and on exit (also by exception) removes it and puts
> back what it replaced; a host's own instrumentation, processors and exporters
> keep working throughout, and a provider the caller owns is never shut down.
