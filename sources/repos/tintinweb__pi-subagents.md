---
repo: tintinweb__pi-subagents
url: https://github.com/tintinweb/pi-subagents
commit: a356a124e10e3b7ed1b64ac7d66f69713532be7e
studied: 2026-11-16
files_read: [README.md, AGENTS.md, CHANGELOG.md, docs/workflows.md, docs/rpc.md, docs/packages.md, src/agent-runner.ts, src/status-note.ts, src/memory.ts, src/prompts.ts, src/context.ts, src/nested-tools.ts, src/workflow/journal.ts, src/workflow/worker-source.ts, src/workflow/runtime.ts, src/workflow/tool-description.ts]
---
An extension for the pi coding agent that adds Claude Code-style sub-agents (background/foreground spawn, steer, resume, nested delegation, per-agent memory, worktree isolation) and a scripted `SubagentWorkflow` tool where a model-written JavaScript program fans out, pipelines and verifies many subagents.

## Items

### 1. technique: Soft turn limit: at max_turns the agent is steered to wrap up immediately, then hard-aborted only after 5 grace turns; resumed runs get a fresh budget
file: `src/agent-runner.ts`
> if (!run.steered && turnCount >= options.maxTurns) {
>           run.steered = true;
>           session.steer("You have reached your turn limit. Wrap up immediately — provide your final answer now.");
>         } else if (run.steered && turnCount >= options.maxTurns + graceTurns) {
>           run.aborted = true;
>           session.abort();
file: `README.md`
> 2. Up to 5 grace turns to finish cleanly
> 3. Hard abort only after the grace period

### 2. technique: Non-normal subagent outcomes carry an explicit status note (stopped / aborted / steered) phrased as state, never as instruction, and never naming the retrieval tool, so the parent neither mistakes partial output nor invents an id to fetch more
file: `src/status-note.ts`
> * Explicit parenthetical note for a non-normal terminal outcome, so the parent
>  * agent can't mistake partial output for a completed result. Empty string for a
>  * clean completion (and any unknown/non-terminal status).
file: `src/status-note.ts`
> * Every clause is a statement about state, never an instruction to act, and
>  * `get_subagent_result` is never named — naming the tool we steer away from only
>  * raises its salience. Two instructions were tried here and cut: "re-spawn with
>  * a higher max_turns" (pushes a fresh multi-minute run to save one wasted tool
>  * call) and, on `stopped`, "ask before restarting it" (restates the lead, and
>  * presumes someone is present to ask — false under `pi -p`, in scheduled jobs,
>  * and in any background-driven run). Nothing here can measure whether wording
>  * improves parent behavior, so removing a false cue (which cannot induce new
>  * behavior) and adding an instruction (which can) are not equally safe bets.
>  * Don't add either back without a way to measure it.

### 3. idea: Without a way to measure their effect, removing a false cue from model-facing text is safer than adding a new instruction, because only an instruction can induce new behavior
file: `src/status-note.ts`
> * improves parent behavior, so removing a false cue (which cannot induce new
>  * behavior) and adding an instruction (which can) are not equally safe bets.

### 4. technique: Workflow resume replays the longest unchanged prefix of agent() calls from a JSONL journal keyed by position plus a sha256 of the call payload; a journaled failure ends the prefix so the failed agent is retried
file: `src/workflow/journal.ts`
> * Each entry is keyed by both its position in the run and a hash of everything
>  * that decides what that agent does. A replay walks positions in order and
>  * stops reusing at the first entry that does not match — every call from there
>  * on runs live. Reusing later matches out of order would be reusing a result
>  * produced under different upstream conditions: the same prompt at position 12
>  * of a *different* run is not the same work, because what fed it changed.
>  *
>  * A failed agent is journaled as a failure and never replayed as one. Resuming
>  * a run that died at agent 5 exists to retry agent 5, so the prefix ends there
>  * and 5 onwards run live — the alternative would make a failure permanent.
file: `src/workflow/journal.ts`
> return createHash("sha256").update(canonical).digest("hex").slice(0, 32);

### 5. technique: Orchestration scripts run in a vm with code generation off and a prelude that makes Date.now(), Math.random() and argless new Date() throw, so a replayed journal cannot silently diverge
file: `src/workflow/worker-source.ts`
> * Determinism is enforced because a workflow's journal is replayed by prefix on
>  * resume: a script that reads the clock produces a different prefix on the
>  * second run and the replay silently diverges.
file: `src/workflow/worker-source.ts`
> " RealDate.now = function () { return die(\"Date.now()\"); };" +
>   " Math.random = function () { return die(\"Math.random()\"); };" +
file: `docs/workflows.md`
> The sandbox is a determinism and accident boundary, not a defence against a deliberately hostile script: the injected globals are host closures, and disabled code generation is what actually stops one being used to compile anything.

### 6. technique: A per-agent `gate` shell command runs after the agent finishes; a non-zero exit turns it into a failed agent whose error is the command output, so success is verified by running rather than by asking a model
file: `src/workflow/runtime.ts`
> * Turn a failing gate into a failing agent.
>  *
>  * Deliberately no new state, no new entry type: a gated agent whose command
>  * fails is *a failed agent*, so the card, the dialog and `agent()`'s `null`
>  * return all handle it with the code they already have. The command output
>  * becomes the error, because that is the thing worth reading.
file: `docs/workflows.md`
> Recognize it by `gate: 'npm test'` on the fix agent. An LLM judging whether a fix works is a weaker signal than the test suite; this is the difference between a result that is *verified* and one that is merely *claimed*.

### 7. idea: For unknown-size discovery, loop finders until K consecutive rounds find nothing new, and dedup against everything seen (not only confirmed), or judge-rejected findings recur and the loop never converges
file: `src/workflow/tool-description.ts`
> - Loop-until-dry: for unknown-size discovery (bugs, issues, edge cases), keep spawning finders until K consecutive rounds return nothing new. Simple counters (while count < N) miss the tail.
file: `src/workflow/tool-description.ts`
> // dedup vs \`seen\`, NOT \`confirmed\` — else judge-rejected findings reappear every round and it never converges.

### 8. idea: Verifiers should be adversarial (prompted to refute, default refuted when uncertain, majority kills) and perspective-diverse; diversity catches failure modes that N identical refuters cannot
file: `src/workflow/tool-description.ts`
> - Adversarial verify: spawn N independent skeptics per finding, each prompted to REFUTE. Kill if ≥majority refute. Prevents plausible-but-wrong findings from surviving.
file: `src/workflow/tool-description.ts`
> - Perspective-diverse verify: when a finding can fail in more than one way, give each verifier a distinct lens (correctness, security, perf, does-it-reproduce) instead of N identical refuters — diversity catches failure modes redundancy can't.

### 9. technique: Workflow children get a system-prompt block saying their final message IS the return value read by a script, so they return bare data and do not pad the next stage's input tokens
file: `src/prompts.ts`
> Your final message IS the return value of this task. A workflow script captures it and passes it to the next stage; no person reads it.
> Return only the answer, in exactly the shape the prompt asks for — no preamble, no summary of what you did, no offer to continue.
file: `src/prompts.ts`
> * next stage's prompt. Without this, children answer the way every other
>    * subagent does (a report addressed to a reader), and the padding becomes
>    * input tokens for the stage downstream.

### 10. technique: In append mode the subagent prompt starts with the parent's system prompt unchanged and places the per-agent tag after it, so every spawn shares an identical cacheable byte prefix with the parent
file: `src/prompts.ts`
> * is prepended; in append mode it follows the shared inherited content so the
>  * parent prompt forms an identical, cacheable byte prefix with the parent
>  * session (the LLM's KV cache can then reuse those tokens across every spawn).

### 11. technique: inherit_context forks the parent conversation as text: user and assistant text plus compaction summaries, with tool results skipped as too verbose
file: `src/context.ts`
> // Skip toolResult messages — too verbose for context
>     } else if (entry.type === "compaction") {
>       // Include compaction summaries — they're already condensed

### 12. technique: Per-agent persistent memory is a MEMORY.md index (first 200 lines injected into the system prompt) linking typed memory files; agents without write/edit tools get a read-only memory block
file: `src/memory.ts`
> const MAX_MEMORY_LINES = 200;
file: `src/memory.ts`
> - MEMORY.md is an index file — keep it concise (under 200 lines). Lines after 200 are truncated.
> - Store detailed memories in separate files within ${memoryDir}/ and link to them from MEMORY.md.
file: `README.md`
> Memory uses a `MEMORY.md` index file and individual memory files with frontmatter. Agents with write tools get full read-write access. **Read-only agents** (no `write`/`edit` tools) automatically get read-only memory — they can consume memories written by other agents but cannot modify them. This prevents unintended tool escalation.

### 13. technique: Nested delegation is off by default, enforced by an allowlist that is strict (no fallback agent) and a depth cap of 2; an agent at the cap gets no nested tools at all, because delegation grants the union of children's privileges
file: `src/nested-tools.ts`
> let maxSubagentDepth = 2;
file: `src/agent-runner.ts`
> // At (or past) the cap this agent can never spawn, so it can never own a child
>   // to fetch from or steer either — inject nothing rather than three tools whose
>   // every call is an error. This is also what makes `maxSubagentDepth` 0/1 mean
>   // "nesting off" instead of "nesting always fails".
file: `README.md`
> **The allowlist is a privilege boundary, not just a routing hint.** A child runs with *its own* `tools:`, `extensions:`, and `isolated:` — the parent's restrictions are not inherited — so delegation grants the parent the union of what the listed agents can do. The read-only agent above can write and run commands through any listed agent that can, and `all` reaches every enabled agent including `general-purpose`. Choose the list as carefully as you would choose `tools:` itself; that is the main reason this is default-off.

### 14. technique: Worktree-isolated agents get a prompt block telling them to work only in the copy even if other instructions name the main checkout, because inherited prompts otherwise walked agents back into the shared tree; the docs state it is a directive, not a sandbox
file: `src/prompts.ts`
> // A worktree agent is told its cwd twice: by the env block above (the copy)
>   // and by whatever names the main checkout — the inherited parent prompt in
>   // append mode, or the task prompt in either mode. It follows the latter and
>   // works in the shared tree (#187), so resolve the contradiction explicitly.
file: `README.md`
> The agent's system prompt names the worktree as an isolated copy and tells it to work only there, even if other instructions name the main checkout — otherwise an inherited parent prompt or a task prompt mentioning the project path walks it straight back out of the copy. This is a directive, not a sandbox: an agent with shell access can still `cd` out, so don't rely on `isolation` alone to protect the main checkout.

### 15. finding: Enabling workflows adds about 5k tokens (about 22 KB) of tool description to every turn's system prompt; the full Agent tool description is about 1,400 tokens and the compact mode about 75% smaller
file: `CHANGELOG.md`
> > **ℹ️ Context cost — a session with workflows on carries ~5k tokens more system prompt.** `SubagentWorkflow`'s description is Claude Code's, ported verbatim — about 22 KB of scripting contract, since a model that has to guess the API writes scripts that fail on the first call — and it sits in the tool spec of every turn, not only the ones that run a workflow. `workflowsEnabled: false` is how to get that context back: the tool is never registered, so none of it reaches the prompt.
file: `README.md`
> **Tool description** (`toolDescriptionMode`, default `"full"`): which Agent tool description the LLM sees. `"full"` is the rich Claude Code-style prompt (~1,400 tokens with the default agents); `"compact"` is ~75% smaller — one-line agent type list, terse usage notes — for small/local models where tool-spec tokens are expensive. Per-option details stay in the parameter descriptions in every mode (the parameter schema is never customizable). Applies on the next pi session.
limits: approximate sizes; the 1,400 figure is "with the default agents"; no measurement method, model or tokenizer stated

### 16. instance: The workflow tool description forbids calling it unless the user explicitly opts into multi-agent orchestration in their own words, because a workflow can spawn dozens of agents and consume many tokens (unmeasured)
file: `src/workflow/tool-description.ts`
> ONLY call this tool when the user has explicitly opted into multi-agent orchestration. Workflows can spawn dozens of agents and consume a large amount of tokens; the user must request that scale, not have it inferred. Explicit opt-in means one of:

### 17. instance: Dropped asking the model not to request worktree isolation on large repos; a repo setting now removes the parameter and its prose from the tool schema, since leftover prose teaches the model to pass an undeclared parameter (unmeasured) (the case to avoid)
file: `CHANGELOG.md`
> On a repo large enough that every worktree costs real time and disk, the only defence was asking the model not to request one. Set `"worktreeIsolation": false` in `subagents.json` (or `/agents → Settings → Worktree isolation`) and the `Agent` tool's `isolation` parameter is dropped from the schema entirely, along with the usage-note bullet describing it and the `/agents` generator's frontmatter field — the same trade `schedule` already makes when scheduling is disabled, and necessary, since prose left behind teaches the model to pass a parameter that is no longer declared and to report a branch that was never created.
