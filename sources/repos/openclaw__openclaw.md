---
repo: openclaw__openclaw
url: https://github.com/openclaw/openclaw
commit: a4d32afaaa320f0efb3616ee67174908b952a44a
studied: 2026-11-16
files_read: [docs/concepts/session-pruning.md, docs/concepts/compaction.md, docs/concepts/memory-architecture.md, docs/concepts/memory-provenance.md, docs/concepts/system-prompt.md, docs/concepts/subagent-yield-handoff.md, docs/concepts/personal-agent-benchmark-pack.md, docs/tools/tokenjuice.md, docs/tools/loop-detection.md, docs/tools/tool-search.md, docs/tools/self-learning.md, src/agents/embedded-agent-runner/tool-result-truncation.ts, src/agents/embedded-agent-runner/post-compaction-loop-guard.ts, src/agents/tool-search.ts, src/agents/system-prompt.ts, packages/agent-core/src/harness/compaction/utils.ts, packages/agent-core/src/harness/compaction/summarization-completion.ts, packages/ai/src/utils/system-prompt-cache-boundary.ts, extensions/memory-core/src/dreaming-consolidation-candidates.ts, extensions/memory-core/src/short-term-promotion-record.ts]
---
OpenClaw is a large always-on personal agent runtime (gateway, channels, plugins, memory, sub-agents) with extensive docs on how it manages context, memory and tool loops.

## Items

### 1. technique: Cache-TTL pruning soft-trims old tool results over 4,000 chars to first/last 1,500 chars, and hard-clears them to a placeholder once context is at least 50% full with 50,000 prunable chars
file: `src/agents/embedded-agent-runner/tool-result-truncation.ts`
> const projected =
>     text.length <= 4_000
>       ? text
>       : `${sliceUtf16Safe(text, 0, 1_500)}\n...\n${sliceUtf16Safe(text, -1_500)}\n\n` +
>         `[Tool result trimmed: kept first 1500 chars and last 1500 chars of ${text.length} chars.]`;
file: `src/agents/embedded-agent-runner/tool-result-truncation.ts`
> if (
>     totalChars / charWindow >= 0.5 &&
>     settings.hardClear &&
>     eligible.reduce((sum, candidate) => sum + candidate.chars, 0) >= 50_000
>   ) {
file: `docs/concepts/session-pruning.md`
> Two safety rules apply regardless of thresholds: the last three assistant turns are never pruned, and nothing before the session's first user message is ever pruned (protects bootstrap reads like `SOUL.md`/`USER.md`).
file: `docs/concepts/session-pruning.md`
> 3. **Soft-trim** oversized tool results: results over 4,000 characters keep their first and last 1,500 characters with `...` in between.
> 4. If context usage is still at or above roughly 50% and at least 50,000 characters of prunable tool content remain, **hard-clear** those results. A hard clear replaces the content of each result with a placeholder. The default placeholder is `[Old tool result content cleared]`, and `agents.defaults.contextPruning.hardClear.placeholder` changes it. Set `hardClear.enabled: false` to skip this step.

### 2. idea: Prune tool output only after the prompt-cache TTL has expired, and store the pruned view so later requests replay identical bytes, since every prune invalidates the cached prefix
file: `docs/concepts/session-pruning.md`
> Clearing invalidates the prompt cache from the first cleared result;
> `clear_at_least` prevents a clearing event that would remove too few tokens to
> justify the new cache write.
file: `docs/concepts/session-pruning.md`
> 1. Wait for the cache TTL to expire. When you turn on `cache-ttl` mode and set no `ttl`, the TTL is 5 minutes.

### 3. technique: Compaction caps summarizer input at 160,000 chars: newest messages get 0.5 of budget, older user messages 0.25 (each at most 2,000 chars), oldest 0.1; gaps are marked and the summarizer told not to guess
file: `packages/agent-core/src/harness/compaction/utils.ts`
> export const MAX_SUMMARY_INPUT_CHARS = 160_000;
> const MAX_SAMPLED_ENTRY_CHARS = 6_000;
file: `packages/agent-core/src/harness/compaction/utils.ts`
> const SUMMARY_INPUT_TAIL_SHARE = 0.5;
> const SUMMARY_INPUT_USER_SHARE = 0.25;
> const SUMMARY_INPUT_HEAD_SHARE = 0.1;
> const SUMMARY_INPUT_MIDDLE_SLICES = 8;
> // Older user messages share their budget evenly, within these bounds each.
> const MAX_USER_ENTRY_CHARS = 2_000;
file: `packages/agent-core/src/harness/compaction/summarization-completion.ts`
> "Some conversation entries were left out of this input where marked. Do not guess what they said. Keep facts from the previous summary that the shown entries do not change.";
file: `docs/concepts/compaction.md`
> Built-in compaction summarizes the older history in one model request, whatever the size of the session or the context window. A split turn adds one request for the turn prefix, and a failed safeguard quality audit adds one request per corrective attempt. Each request's conversation input is capped at 160,000 characters (about 40,000 tokens), or less when the summarizer's own context window is smaller. A larger history is filled in this order: the newest messages verbatim, in half of that budget; your older messages, which carry the asks, decisions and corrections, in a quarter, each trimmed to at most 2,000 characters and spread evenly across the history when they do not all fit; the oldest messages, in a tenth; and evenly spaced runs of the remaining messages, trimmed to 6,000 characters each. Each gap is marked with the number of messages left out, and the summarizer is told not to guess their content and to keep the previous summary's facts. Chinese, Japanese, and Korean (CJK) characters count by their approximate token weight. The bound applies to the summarizer input only; the transcript keeps every message.

### 4. idea: Bound the summarizer's input, not the session, so compaction latency and cost stay flat as context windows grow; older user messages deserve a reserved share because they carry asks, decisions and corrections
file: `packages/agent-core/src/harness/compaction/utils.ts`
>  * characters (about 40k tokens). Summary latency and cost follow this bound, not
>  * the session size, so a 1M-token window compacts as fast as a 128k one.
file: `docs/concepts/compaction.md`
> your older messages, which carry the asks, decisions and corrections, in a quarter

### 5. technique: After auto-compaction a guard watches the next 3 tool calls and aborts the run if the same tool repeats with identical args and identical result, proving compaction did not break the loop
file: `src/agents/embedded-agent-runner/post-compaction-loop-guard.ts`
> const DEFAULT_WINDOW_SIZE = 3;
file: `src/agents/embedded-agent-runner/post-compaction-loop-guard.ts`
>     // Compare full tool name + args + result. Repeated args alone can be legitimate polling;
>     // identical results after compaction prove the compression did not change the loop.

### 6. idea: Loop detection should hash stable outcomes and strip volatile metadata (durations, PIDs, IDs, nonces), so a new failure cause resets the streak but cosmetic changes do not count as progress
file: `docs/tools/loop-detection.md`
> For `exec`, no-progress hashing compares stable command outcomes (status,
> exit code, timed-out flag, output) and ignores volatile runtime metadata such
> as duration, PID, session ID, and working directory.

### 7. technique: Every memory carries a closed origin class (owner, agent, untrusted, system); merges keep the least-trusted class, and only owner/agent entries from interactive sessions may be promoted to durable memory
file: `extensions/memory-core/src/short-term-promotion-record.ts`
>   const priority = ["owner", "agent", "system", "untrusted"] as const;
file: `extensions/memory-core/src/dreaming-consolidation-candidates.ts`
> export function isConsolidationCandidateEligible(candidate: PromotionCandidate): boolean {
>   const trustedOrigin =
>     candidate.provenance?.originClass === "owner" || candidate.provenance?.originClass === "agent";
file: `docs/concepts/memory-architecture.md`
> Classification is conservative: content whose provenance cannot be determined
> is treated as `untrusted` if externally derived and `system` if it contains runtime instructions.
> It is never defaulted to `owner`.

### 8. idea: Auto-captured memory degrades into restated instructions, heartbeat noise and recall loops; block durable writes from cron, heartbeat and sub-agent sessions and never re-extract content that came from memory
file: `docs/concepts/memory-architecture.md`
> - **Session-kind gating.** Cron, heartbeat, and sub-agent sessions do not
>   produce durable memory candidates. They can write task artifacts, but
>   nothing they emit is eligible for promotion.
> - **Recall-loop prevention.** Content that was injected into context from
>   memory (bootstrap files, search results, recalled transcript excerpts) is
>   structurally marked and never re-extracted as a new memory. A fact recalled
>   one hundred times stays one fact.

### 9. instance: Network-sourced tool results taint the rest of the turn, so memory classifies later assistant text as untrusted until the next user message (unmeasured)
file: `docs/concepts/memory-architecture.md`
> Content origin also propagates within a turn. When a tool result declares
> network-sourced content (web fetches, browser reads, search results), the rest
> of that turn is marked tainted: every assistant message produced after that
> result carries the taint, and memory classification treats it as `untrusted`
> even inside an owner turn. The taint clears on the next user message.

### 10. technique: The system prompt carries an explicit cache-boundary marker; stable workspace context goes above it and volatile per-turn, tool and channel guidance below, keeping the cached prefix byte-identical
file: `packages/ai/src/utils/system-prompt-cache-boundary.ts`
> export const SYSTEM_PROMPT_CACHE_BOUNDARY = "\n<!-- OPENCLAW_CACHE_BOUNDARY -->\n";
file: `src/agents/system-prompt.ts`
>     // Capability-gated reply guidance stays below the cache boundary so channel changes
>     // cannot alter the byte-identical stable prefix shared across sessions.

### 11. technique: Tool Search defers schemas behind search/describe/dispatch controls; untrusted remote tool descriptions are scanned to at most 4x180 chars and compacted to 180 before entering context
file: `src/agents/tool-search.ts`
> const MAX_BATCH_CANDIDATE_DESCRIPTION_CHARS = 180;
> const MAX_BATCH_CANDIDATE_DESCRIPTION_SCAN_CHARS = MAX_BATCH_CANDIDATE_DESCRIPTION_CHARS * 4;
file: `src/agents/tool-search.ts`
>   // Remote catalog descriptions are untrusted. Bound the scanned prefix before
>   // normalization so repeated batch matches cannot amplify attacker-sized text.
file: `docs/tools/tool-search.md`
> may be discoverable. Their untrusted names and descriptions are not copied into
> the system prompt.

### 12. instance: Bootstrap files are capped at 20000 chars each and 60000 total with a fixed truncation notice; sub-agents receive only AGENTS.md to keep their context small (unmeasured)
file: `docs/concepts/system-prompt.md`
> | Per-file max characters | `agents.defaults.bootstrapMaxChars`      | 20000   |
> | Total across all files  | `agents.defaults.bootstrapTotalMaxChars` | 60000   |
file: `docs/concepts/system-prompt.md`
> Sub-agent sessions only inject `AGENTS.md` (other bootstrap files are filtered out to keep sub-agent context small).

### 13. instance: Background self-learning reviews a session every 10 model iterations and saves lessons as learned skills; skills unused for 30 days are archived (unmeasured)
file: `docs/tools/self-learning.md`
> OpenClaw counts model iterations per session, across turns. When a session
> reaches 10 since its last review, a review is queued and the count starts over.
file: `docs/tools/self-learning.md`
> - **Unused-skill cleanup** archives learned skills unused for 30 days. See

### 14. finding: Dropped an opt-in (off by default) unknown-tool loop guard; a hallucinated or removed tool then looped "Tool X not found" until the full run timeout. The guard is now always on (default threshold 10) (the case to avoid)
file: `CHANGELOG/2026.4.15.md`
> - Agents/tool-loop: enable the unknown-tool stream guard by default. Previously `resolveUnknownToolGuardThreshold` returned `undefined` unless `tools.loopDetection.enabled` was explicitly set to `true`, which left the protection off in the default configuration. A hallucinated or removed tool (for example `himalaya` after it was dropped from `skills.allowBundled`) would then loop "Tool X not found" attempts until the full embedded-run timeout. The guard has no false-positive surface because it only triggers on tools that are objectively not registered in the run, so it now stays on regardless of `tools.loopDetection.enabled` and still accepts `tools.loopDetection.unknownToolThreshold` as a per-run override (default 10).
limits: none stated

### 15. instance: Dropped implicit admin scopes on agent tool gateway calls for per-method least-privilege scopes and centralized owner-only tool policy, to prevent non-owner DM privilege escalation (a reported vulnerability) (unmeasured) (the case to avoid)
file: `CHANGELOG/2026.2.19.md`
> - Security/Gateway/Agents: remove implicit admin scopes from agent tool gateway calls by classifying methods to least-privilege operator scopes, and enforce owner-only tooling (`cron`, `gateway`, `whatsapp_login`) through centralized tool-policy wrappers plus tool metadata to prevent non-owner DM privilege escalation.

### 16. finding: Dropped returning raw JSON error payloads as the output of failed exec tool calls; models parroted them back to users. Timeouts and other non-success outcomes now return plain text (the case to avoid)
file: `CHANGELOG/2026.3.22.md`
> - Agents/exec: return plain-text failed tool output for timeouts and other non-success exec outcomes so models no longer parrot raw JSON error payloads back to users. (#52508) Thanks @martingarramon.
limits: none stated

### 17. finding: Dropped writing dreaming phase blocks inline into daily memory files (default now separate files); daily memory was dominated by structured candidate output and the ingestion scanner competed with hundreds of phase-block lines per run (the case to avoid)
file: `CHANGELOG/2026.4.15.md`
> - Dreaming/memory-core: change the default `dreaming.storage.mode` from `inline` to `separate` so Dreaming phase blocks (`## Light Sleep`, `## REM Sleep`) land in `memory/dreaming/{phase}/YYYY-MM-DD.md` instead of being injected into `memory/YYYY-MM-DD.md`. Daily memory files no longer get dominated by structured candidate output, and the daily-ingestion scanner that already strips dream marker blocks no longer has to compete with hundreds of phase-block lines on every run.
limits: none stated (inline stays available as an opt-in)

### 18. technique: OpenClaw steering never interrupts a running tool: after a sequential call finishes, a waiting steer skips the unstarted sequential tail, each skipped call gets a synthetic 'Skipped to process an incoming message.' result, and parallel batches are never skipped
file: `docs/concepts/queue-steering.md`
> 3. A running call finishes. If a steer is waiting afterward, the unstarted sequential tail is skipped.
> 4. In parallel mode, OpenClaw prepares and launches calls together without a steering checkpoint. Waiting steering never skips a parallel batch.
> 5. Every skipped call receives paired tool start/end events and a synthetic result (`Skipped to process an incoming message.`), in assistant source order. The result tells the model that the tool did not run, and the Control UI labels it **Skipped**.
decision: harness-engineering/9 (mechanism): Defines the 'safe point' for steering concretely: between tool calls, dropping the not-yet-started plan, with paired synthetic results so the transcript stays valid.

### 19. instance: OpenClaw notes that steering another person's message into a running turn lets them act with the turn owner's permissions; with collaborative steering off and quiet fallback selected, that input queues as a separate turn under its sender's identity and policy (unmeasured)
file: `docs/concepts/queue-steering.md`
> `messages.queue.allowCollaborativeSteering` defaults to `true`. Operators can set it to `false` to keep participants’ executions separate. When Bob's admitted human input joins Alice's active turn in the same conversation, the execution keeps Alice's identity and prepared permissions. Bob can influence actions using permissions Alice has that Bob does not.
file: `docs/concepts/queue-steering.md`
> With the option set to `false` and quiet fallback selected, another person’s input queues for a separate execution under their identity and current policy.
decision: harness-engineering/9 (condition): Gives a condition under which steering should give way to queueing: when the sender is not the principal whose permissions the running turn holds.

### 20. instance: OpenClaw returns a steer to the follow-up queue after its 120-second delivery deadline only if it proves the message was withdrawn unconsumed; otherwise it is not replayed. A steer waiting when the model request fails runs later as its own turn (unmeasured)
file: `docs/concepts/queue-steering.md`
> If the built-in runtime reaches its 120-second transcript-delivery deadline and proves that it removed the exact queued message before submission, that input returns to followup custody in its original queue position. Younger steers already accepted by the active run stay there and are not replayed. A timeout without proven withdrawal remains non-replayable because the runtime may still consume the input; this also applies to the native Codex confirmation timeout.
file: `docs/concepts/queue-steering.md`
> When a model request fails while a steered message is still waiting, that message does not take over the turn: OpenClaw retries or falls back for the original message, and the steered message runs as its own turn afterwards.
decision: harness-engineering/9 (condition): Refines 'never dropped when a steer fails': fall back to the queue only when the steer provably was not consumed, so the message is not delivered twice.
