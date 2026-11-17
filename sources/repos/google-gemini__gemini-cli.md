---
repo: google-gemini__gemini-cli
url: https://github.com/google-gemini/gemini-cli
commit: 1930f25394c4b6338b64ffdb43083fca41614798
studied: 2026-11-16
files_read: [README.md, docs/behavioral-evals.md, evals/README.md, evals/test-helper.ts, evals/statistics-helper.ts, scripts/get_trustworthy_evals.js, scripts/run_regression_check.js, docs/cli/auto-memory.md, docs/cli/model-routing.md, packages/core/src/context/toolOutputMaskingService.ts, packages/core/src/context/chatCompressionService.ts, packages/core/src/context/toolDistillationService.ts, packages/core/src/services/loopDetectionService.ts, packages/core/src/routing/strategies/classifierStrategy.ts]
---
Gemini CLI is Google's open-source terminal coding agent; the repo holds its context management (tool-output masking, history compression), loop detection, model routing, and a behavioral-eval harness with flakiness-aware CI.

## Items

### 1. technique: Mask old tool outputs: protect the newest 50000 tool tokens, and once 30000 prunable tokens accumulate behind them, write each older output to a file and replace it with a head+tail preview and the path.
file: `packages/core/src/context/toolOutputMaskingService.ts`
> export const DEFAULT_TOOL_PROTECTION_THRESHOLD = 50000;
> export const DEFAULT_MIN_PRUNABLE_TOKENS_THRESHOLD = 30000;
file: `packages/core/src/context/toolOutputMaskingService.ts`
> 1. **Protection Window**: Protects the newest `protectionThresholdTokens` (default 50k) tool tokens
>  *    from pruning. Optionally skips the entire latest conversation turn to ensure full context for
>  *    the model's next response.
file: `packages/core/src/context/toolOutputMaskingService.ts`
>         // General tools: Head + Tail preview (250 chars each)
>         if (content.length > 500) {
>           preview = `${content.slice(0, 250)}\n... [TRUNCATED] ...\n${content.slice(-250)}`;

### 2. idea: When pruning context, target tool outputs and keep user text and model reasoning, since intent and logic are harder for the model to recover than re-fetchable data; exempt high-signal tools such as skill activation and ask-user.
file: `packages/core/src/context/toolOutputMaskingService.ts`
>         // Tool outputs (functionResponse) are the primary targets for pruning because
>         // they often contain voluminous data (e.g., shell logs, file content) that
>         // can exceed context limits. We preserve other parts—such as user text,
>         // model reasoning, and multimodal data—because they define the conversation's
>         // core intent and logic, which are harder for the model to recover if lost.

### 3. technique: Compress history at 0.5 of the token limit, keeping the latest 0.3 verbatim; summarise the rest into a state_snapshot that must merge any previous snapshot, then run a second probe turn asking the model what the snapshot omitted.
file: `packages/core/src/context/chatCompressionService.ts`
> export const DEFAULT_COMPRESSION_TOKEN_THRESHOLD = 0.5;
file: `packages/core/src/context/chatCompressionService.ts`
> const COMPRESSION_PRESERVE_THRESHOLD = 0.3;
file: `packages/core/src/context/chatCompressionService.ts`
>       ? 'A previous <state_snapshot> exists in the history. You MUST integrate all still-relevant information from that snapshot into the new one, updating it with the more recent events. Do not lose established constraints or critical knowledge.'
file: `packages/core/src/context/chatCompressionService.ts`
>                 text: 'Critically evaluate the <state_snapshot> you just generated. Did you omit any specific technical details, file paths, tool results, or user constraints mentioned in the history? If anything is missing or could be more precise, generate a FINAL, improved <state_snapshot>. Otherwise, repeat the exact same <state_snapshot> again.',

### 4. technique: Retrieval tool outputs (read_file, grep, glob) are exempt from collapsing into 2048-byte snippets, but only up to 64 KB of older retrieval output; recent 3 tool turns stay at full fidelity.
file: `packages/core/src/context/chatCompressionService.ts`
> export const RECENT_TURNS_PROTECTED = 3;
file: `packages/core/src/context/chatCompressionService.ts`
> export const COLLAPSED_FUNCTION_RESPONSE_MAX_BYTES = 2048; // 2 KB
file: `packages/core/src/context/chatCompressionService.ts`
> export const MAX_EXEMPT_RETRIEVAL_HISTORY_BYTES = 64 * 1024; // 64 KB

### 5. technique: Two-tier loop detection: after 30 turns a cheap model judges "unproductive state" every 5 to 15 turns (interval shrinks with its confidence); a loop is declared only if a second model also reports confidence of at least 0.9.
file: `packages/core/src/services/loopDetectionService.ts`
> const LLM_CHECK_AFTER_TURNS = 30;
file: `packages/core/src/services/loopDetectionService.ts`
> const MIN_LLM_CHECK_INTERVAL = 5;
file: `packages/core/src/services/loopDetectionService.ts`
> const MAX_LLM_CHECK_INTERVAL = 15;
file: `packages/core/src/services/loopDetectionService.ts`
> const LLM_CONFIDENCE_THRESHOLD = 0.9;
file: `packages/core/src/services/loopDetectionService.ts`
>     // Double check with configured model
file: `packages/core/src/services/loopDetectionService.ts`
>     this.llmCheckInterval = Math.round(
>       MIN_LLM_CHECK_INTERVAL +
>         (MAX_LLM_CHECK_INTERVAL - MIN_LLM_CHECK_INTERVAL) *
>           (1 - unproductive_state_confidence),

### 6. technique: Route each request to a fast or strong model by an LLM classifier with a rubric keyed on operational complexity (4+ steps or tool calls goes to pro, 1-3 to flash), returning JSON with reasoning first.
file: `packages/core/src/routing/strategies/classifierStrategy.ts`
> 1.  **High Operational Complexity (Est. 4+ Steps/Tool Calls):** Requires dependent actions, significant planning, or multiple coordinated changes.
file: `packages/core/src/routing/strategies/classifierStrategy.ts`
> A task is SIMPLE (Choose \`${FLASH_MODEL}\`) if it is highly specific, bounded, and has Low Operational Complexity (Est. 1-3 tool calls). Operational simplicity overrides strategic phrasing.

### 7. idea: Evaluate agents by asserting on tool calls and their arguments, not on final prose, and require each eval to fail before the prompt or tool change it accompanies.
file: `docs/behavioral-evals.md`
> Behavioral evaluations are automated tests designed to assert on the
> **behavior** of the Gemini CLI agent (e.g., verifying which tools are called,
> checking call ordering, or avoiding destructive commands) rather than checking
> the final prose output.
file: `evals/README.md`
> - **Fail First**: Have tests that failed before your prompt or tool change. We
>   want to be sure the test fails before your "fix". It's pretty easy to
>   accidentally create a passing test that asserts behaviors we get for free.

### 8. technique: Eval policies by consistency: USUALLY_PASSES evals run only when RUN_EVALS is set (nightly), ALWAYS_PASSES gate every PR; PR checks use only evals with 80% aggregate and 60% daily pass rates over the last 6 nightlies.
file: `evals/test-helper.ts`
>   } else if (
>     !process.env['RUN_EVALS'] &&
>     (policy === 'USUALLY_PASSES' || policy === 'USUALLY_FAILS')
>   ) {
>     it.skip(name, options, fn);
file: `scripts/get_trustworthy_evals.js`
>  * This script analyzes the last 6 days of nightly runs to find tests that meet
>  * strict stability criteria (80% aggregate pass rate and 60% daily floor).

### 9. technique: Separate PR regressions from model noise: a failing eval is retried best-of-4 (2 passes clears it); after 3 failures it is rerun up to 3 times on main, and only a pass on main marks a confirmed regression.
file: `scripts/run_regression_check.js`
>  * If failures occur, it employs a "Best-of-4" retry logic to handle natural flakiness.
>  * For confirmed failures (0/3), it performs Dynamic Baseline Verification by
>  * checking the failure against the 'main' branch to distinguish between
>  * model drift and PR-introduced regressions.
file: `scripts/run_regression_check.js`
>     if (results[testName].passed >= 2) {
file: `scripts/run_regression_check.js`
>     } else if (results[testName].total - results[testName].passed >= 3) {
file: `scripts/run_regression_check.js`
>     while (baselinePasses === 0 && baselineTotal < 3) {

### 10. instance: Auto Memory mines idle past sessions (idle at least three hours, at least 10 user messages) in the background, drafts memory patches and SKILL.md candidates into an inbox, defaults to creating nothing without strong evidence, and applies nothing without user approval (unmeasured).
file: `docs/cli/auto-memory.md`
>     `~/.gemini/tmp/<project>/chats/`. Sessions are eligible only if they have
>     been idle for at least three hours and contain at least 10 user messages.
file: `docs/cli/auto-memory.md`
>     index, reads any sessions that look like they contain durable memory or
>     repeated procedural workflows, and drafts candidates. It defaults to
>     creating no artifacts unless the evidence is strong, so many runs produce no
>     inbox items.
file: `docs/cli/auto-memory.md`
> Memory infers candidates from past sessions, writes reviewable patches or skill
> drafts, and never applies them without your approval.
