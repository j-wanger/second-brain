---
repo: DataDog__dd-trace-js
url: https://github.com/DataDog/dd-trace-js
commit: e3d8bdf24ad7554e02ebc7e9fe80b2d71e293dc9
studied: 2026-11-16
files_read: [AGENTS.md, CLAUDE.md, .agents/skills/llmobs-integration/SKILL.md, .agents/skills/llmobs-testing/references/vcr-cassettes.md, .agents/skills/flaky-test-fixer/SKILL.md, benchmark/sirun/plugin-claude-agent-sdk/README.md, packages/datadog-instrumentations/src/claude-agent-sdk.js, packages/datadog-plugin-claude-agent-sdk/src/tracing.js, packages/dd-trace/src/llmobs/agent-manifest.js, docker-compose.yml]
---
Datadog's Node.js tracing library. Its agent-relevant parts are LLM-observability instrumentation for agent SDKs (Claude Agent SDK, OpenAI Agents, LangChain), a record/replay harness for LLM tests, and a set of agent-facing instructions and skills for working in the repo.

## Items

### 1. technique: Agent runs are traced by merging tracer callbacks into the agent SDK's own lifecycle hooks (PreToolUse, PostToolUse, PostToolUseFailure, SubagentStart/Stop, Stop) rather than reconstructing tool lifecycles by rescanning the event stream.
file: `packages/datadog-instrumentations/src/claude-agent-sdk.js`
>   args[0] = {
>     ...queryArg,
>     options: {
>       ...options,
>       hooks: mergeHooks(options.hooks, buildTracerHooks(sessionCtx)),
>     },
>   }
file: `packages/datadog-instrumentations/src/claude-agent-sdk.js`
>     PreToolUse: [{ hooks: [onPreToolUse] }],
>     PostToolUse: [{ hooks: [onPostToolUse] }],
>     PostToolUseFailure: [{ hooks: [onPostToolUseFailure] }],
>     SubagentStart: [{ hooks: [onSubagentStart] }],
>     SubagentStop: [{ hooks: [onSubagentStop] }],
file: `benchmark/sirun/plugin-claude-agent-sdk/README.md`
> The `hook-indexed` variant models the hook-first approach: SDK hooks provide the
> semantic lifecycle record for each tool, while a single pass over the event
> stream builds cheap chunk indexes for LLM IO enrichment.

### 2. technique: LLM and agent tests replay recorded provider HTTP through a proxy; cassette names hash the request, and regex/JSON normalizers strip nondeterministic agent text (system reminders, env blocks, agent ids, usage) so replay matches.
file: `.agents/skills/llmobs-testing/references/vcr-cassettes.md`
> Names are generated as `{provider}_{path}_{method}_{hash}`, so you never choose or rename one. The
> hash covers the request, which means editing a prompt in a spec orphans its cassette and requires a
> new recording.
file: `.agents/skills/llmobs-testing/references/vcr-cassettes.md`
> A body that carries a request id, a timestamp, a version string, or generated agent text will not
> match on replay.
file: `docker-compose.yml`
>       - VCR_JSON_BODY_NORMALIZERS=metadata.user_id,output_config.effort,timestamp_ms,start_ns

### 3. instance: Agent instructions make "flaky", "pre-existing" and "unrelated" conclusions that need named evidence, forbid weakening assertions or raising timeouts to get green, and require reporting the commands actually run. (unmeasured)
file: `AGENTS.md`
> Treat a failure on your change as caused by the change until you can name evidence proving otherwise. “Flaky”,
> “pre-existing”, and “unrelated” require evidence such as the same failure on the unchanged target branch, a
> tracked known flake, or a passing rerun plus a credible nondeterminism mechanism. Otherwise the cause remains unknown.
file: `AGENTS.md`
> 5. Report the commands run and their results; do not claim validation that was not performed.
file: `.agents/skills/flaky-test-fixer/SKILL.md`
> A passing rerun by itself is evidence of nondeterminism, not proof that the current change is unrelated.

### 4. instance: One skill set in .agents/skills is exposed to several agent harnesses through symlinks in .claude/skills and .cursor/skills, with CLAUDE.md a one-line pointer to AGENTS.md and AGENTS.md routing task types to skills. (unmeasured)
file: `CLAUDE.md`
> See @AGENTS.md
file: `AGENTS.md`
> Load the relevant repository skill when the task matches:
