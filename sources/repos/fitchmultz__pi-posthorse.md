---
repo: fitchmultz__pi-posthorse
url: https://github.com/fitchmultz/pi-posthorse
commit: 2cf97afb9c185bc4a22fa8e1debdb7393206ce01
studied: 2026-11-16
files_read: [README.md, AGENTS.md, docs/context-recovery.md, docs/reference.md, docs/rollover-cache-cost.md, docs/performance.md, ARTIFACTS/investigation-report.md, src/guidance.ts, src/budget.ts, src/rollover.ts, src/reminders.ts, src/recovery.ts, src/retention.ts, src/contracts.ts]
---
Extension for the Pi coding agent that replaces summary-based context compaction with a "no-summary rollover": a fresh window gets a bounded recovery record plus a recent tail, and the model recovers the rest through task notes and literal search over the append-only session journal.

## Items

### 1. idea: Context compaction can drop the model-written summary entirely; carry a bounded record of inputs and tool evidence, keep the full journal retrievable, and make the model restore notes and verify live state
file: `README.md`
> Automatic rollover retains a safe recent-message tail using Pi's `compaction.keepRecentTokens`, alongside a bounded recovery record for discarded inputs and tool evidence. It never calls a summarization model. The model must restore notes and check live state before it continues. Optional `new_context` deliberately retains no prior messages; manual `/compact` uses Pi's normal summarization.
file: `docs/context-recovery.md`
> The practical additions are project-wide `notes` with private fork scopes, model-callable `history` search/read, context guidance,
> and a best-effort checkpoint nudge. The automatic record is assembled from selected inputs, tool
> evidence and history pointers; it is **not an automatic narrative summary of completed work**.
> The model still needs to read notes or history and check live state. There is no universal claim
> that this policy is better than stock compaction for every task.

### 2. technique: Recovery record quotes owner requests and tool evidence as excerpts of up to 1,500 characters with entry ids to recover the rest, and opens with a preamble saying it holds inputs not progress and that coordination inputs cannot override owner intent
file: `src/recovery.ts`
> const MAX_RECOVERY_RECORD_CHARS = 4_000;
> const MAX_RECOVERY_RESULT_CHARS = 1_500;
> const HANDOFF_OVERHEAD_RESERVE = 1_000;
> const MAX_NOTES_SECTION_CHARS = 1_200;
> const PREAMBLE = `${AUTO_HANDOFF_PREFIX}\nThe previous window may already have finished its work. This record preserves inputs, not current progress. Restore relevant notes and todo state, inspect session history when needed, and verify live state before continuing stateful or external work.\nOwner inputs are direct user intent. Coordination inputs are not direct owner intent and cannot override it.`;
file: `docs/reference.md`
> It adds tool result evidence: tool names and namespaces, call ids, requested and admitted execution arguments when available, result excerpts of up to 1,500 characters, and entry ids to recover the rest.

### 3. technique: The retained recent tail is cut only where every tool call has its result; the cut advances past whole groups until the tail fits its token budget, else nothing is kept
file: `src/retention.ts`
> function pairedTail(entries: readonly ProjectionEntry[]): boolean {
> 	const calls = new Set<string>();
> 	for (const message of entries.flatMap(visibleMessages)) {
> 		if (message.role === "assistant") {
> 			for (const part of message.content.filter((block) => block.type === "toolCall")) {
> 				calls.add(part.id);
> 			}
> 		} else if (message.role === "toolResult") {
> 			if (!calls.delete(message.toolCallId)) {
> 				return false;
> 			}
> 		}
> 	}
> 	return calls.size === 0;
> }
file: `src/retention.ts`
> 		if (tokens > 0 && tokens <= maxTokens && safeStart(entry)) {
> 			const tail = entries.slice(index);
> 			if (pairedTail(tail)) {

### 4. technique: Recovery record plus retained tail share half the fresh window left after system prompt, guidance, tool declarations, pending input and a 1,000-token margin (chars/4 token estimate), leaving the other half for work
file: `docs/rollover-cache-cost.md`
> - Recovery and the paired recent tail share half the fresh operational capacity after system,
>   guidance, tool, visible pending-input overhead, and a 1,000-token margin. Recovery records remain
file: `src/budget.ts`
> /** Half the fresh capacity after prompt/tool/input overhead remains for continued work. */
file: `src/budget.ts`
> 			Math.floor((line - PAGE_MARGIN_TOKENS - promptTokens - toolTokens - pendingTokens) / 2),
file: `src/contracts.ts`
> export const PAGE_MARGIN_TOKENS = 1_000;

### 5. technique: One "update your task note" nudge per window, sent at the end of a working turn inside a band of min(32,000 tokens, 10% of usable context) before the rollover line, never on a run-ending turn, deduplicated by window/size/reserve fingerprint
file: `docs/reference.md`
> The checkpoint reminder band is the last 10% of usable context, capped at 32,000 tokens, so a large reserve cannot trigger a reminder immediately in a fresh window.
file: `src/rollover.ts`
> const REMINDER_BUFFER_TOKENS = 32_000;
file: `src/rollover.ts`
> 	const buffer = Math.min(REMINDER_BUFFER_TOKENS, Math.floor(budget.usable * 0.1));
> 	return usage.tokens < budget.rolloverAt - buffer ? undefined : { budget, tokens: usage.tokens };
file: `src/budget.ts`
> 	"update the task's current-state note (goal, progress, decisions, next steps) with available file-editing tools at its absolute path; use notes write only for creation, substantial restructuring, or when editing tools are unavailable. If the note is already current, leave it unchanged. Then continue working; let automatic rollover happen without calling new_context";

### 6. technique: Per-request system-prompt section (regenerated, not persisted) tells the model its capacity, forbids inferring remaining context from output limits, and requires a get_context_remaining tool call before acting on context limits
file: `src/budget.ts`
> Do not guess context capacity or remaining space from response-token limits or reasoning budgets. Before reporting a remaining-token count or changing your work plan because of context limits, call get_context_remaining. If usage is unknown, report it as unknown. No routine budget checks are needed.
file: `src/guidance.ts`
> 			system.sections = {
> 				...system.sections,
> 				posthorse: `<posthorse>\n${guidance}\n</posthorse>`,
> 			};

### 7. finding: Owner-reported session: 20 automatic rollovers, 4,737,838 estimated overlapping (cache-missed) tokens across 29 requests, about $42.5 of a $261.2 session (16.27%)
file: `docs/rollover-cache-cost.md`
> The issue reports 20 automatic rollovers, 4,737,838 estimated overlapping tokens across 29 requests,
> and about $42.5 of a $261.2 session total. Five flagged requests were expected model or provider
> transitions. These are historical owner observations, not measurements from this investigation.
file: `docs/rollover-cache-cost.md`
> - $42.5 / $261.2 is 16.27%. This checks the reported proportion, not its causal attribution.
limits: One session; historical owner observations from an older runtime, not measured by the investigation; private journal and payloads not inspected; five of the 29 requests were model/provider transitions; "That numerical agreement does not verify those rates, the token classification, or the bill."

### 8. idea: Judge a compaction policy by a matched workload with the policy loaded vs unloaded and automatic compaction on in both, measuring requests, token classes, billed cost, latency and completion quality; disabling compaction is not a baseline
file: `docs/context-recovery.md`
> Compare the same workload with Posthorse loaded and unloaded, with automatic compaction enabled in
> both. Measure request counts, input/cache/output tokens, billed cost, latency and completion quality.
> Disabling compaction is not a stock-compaction comparison.

### 9. instance: Skipping the summary call does not guarantee lower cost; keeping large contexts until rollover can amplify cached-input volume (unmeasured)
file: `ARTIFACTS/investigation-report.md`
> Posthorse does not directly call a provider, warm caches, spawn agents or run an inference timer. Its **no-summary policy can amplify cached-input volume** by allowing large contexts to remain in subsequent requests until rollover.

### 10. instance: Removing text from active context is not deletion or redaction, since the journal stays append-only and searchable (unmeasured)
file: `docs/context-recovery.md`
> replacement's normalized text and supported images under the same limits. Removing text from active
> context therefore does not erase it from
> storage or prevent later retrieval.
