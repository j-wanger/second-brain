---
repo: google-gemini__gemini-cli
url: https://github.com/google-gemini/gemini-cli
commit: 1930f25394c4b6338b64ffdb43083fca41614798
studied: 2026-11-16
files_read: [README.md, docs/behavioral-evals.md, evals/README.md, evals/test-helper.ts, evals/statistics-helper.ts, scripts/get_trustworthy_evals.js, scripts/run_regression_check.js, docs/cli/auto-memory.md, docs/cli/model-routing.md, packages/core/src/context/toolOutputMaskingService.ts, packages/core/src/context/chatCompressionService.ts, packages/core/src/context/toolDistillationService.ts, packages/core/src/services/loopDetectionService.ts, packages/core/src/routing/strategies/classifierStrategy.ts, packages/core/src/context/config/profiles.ts, packages/core/src/context/contextManager.ts, packages/core/src/context/processors/rollingSummaryProcessor.ts, packages/core/src/context/processors/blobDegradationProcessor.ts, packages/core/src/context/utils/adaptiveTokenCalculator.ts, packages/core/src/context/utils/tokenCalibration.ts, packages/core/src/safety/conseca/policy-generator.ts, packages/core/src/safety/conseca/policy-enforcer.ts, packages/core/src/safety/conseca/conseca.ts, packages/core/src/policy/policies/conseca.toml, packages/core/src/policy/policies/plan.toml, packages/core/src/agents/local-executor.ts, packages/core/src/agents/skill-extraction-agent.ts, packages/core/src/utils/fastAckHelper.ts, docs/core/subagents.md, docs/cli/model-steering.md, docs/cli/plan-mode.md, docs/reference/policy-engine.md, docs/cli/skills-best-practices.md, docs/tools/tracker.md, docs/release-confidence.md, .gemini/skills/behavioral-evals/references/fixing.md, .gemini/skills/behavioral-evals/references/promoting.md, tools/caretaker-agent/evals/triage/judge.md, tools/caretaker-agent/evals/triage/helpers/generate_golden_spec.md, tools/caretaker-agent/evals/triage/helpers/worktrees.py, tools/caretaker-agent/cloudrun/triage-worker/.gemini/triage_orchestrator.md, tools/gemini-cli-bot/README.md, tools/gemini-cli-bot/brain/scheduled.md, tools/gemini-cli-bot/.gemini/skills/critique/SKILL.md, tools/gemini-cli-bot/.gemini/skills/memory/SKILL.md, .github/workflows/gemini-cli-bot-brain.yml]
deepened: 2026-11-16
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

### 11. technique: Context management as staged processor pipelines on a token budget (retain 65000, max 150000): each new message gets tool masking above 8000 tokens and distillation above 15000; over the retained budget, distill above 3000 and truncate nodes to 4000; a backstop snapshots state.
file: `packages/core/src/context/config/profiles.ts`
>     budget: {
>       retainedTokens: 65000,
>       maxTokens: 150000,
>       coalescingThresholdTokens: 5000,
>     },
file: `packages/core/src/context/config/profiles.ts`
>         name: 'Immediate Sanitization',
>         triggers: ['new_message'],
file: `packages/core/src/context/config/profiles.ts`
>               stringLengthThresholdTokens: 8000,
file: `packages/core/src/context/config/profiles.ts`
>               nodeThresholdTokens: 15000,
file: `packages/core/src/context/config/profiles.ts`
>         name: 'Normalization',
>         triggers: ['retained_exceeded'],
file: `packages/core/src/context/config/profiles.ts`
>               nodeThresholdTokens: 3000,
file: `packages/core/src/context/config/profiles.ts`
>               maxTokensPerNode: 4000,
file: `packages/core/src/context/config/profiles.ts`
>         name: 'Emergency Backstop',
>         triggers: ['gc_backstop'],

### 12. technique: Leave a sentinel where context was cut, so the model knows a tool result existed and was dropped rather than silently missing.
file: `packages/core/src/context/config/profiles.ts`
>   sentinels: {
>     continuation: '[Continuing from previous AI thoughts...]',
>     lostToolResponse:
>       'The tool execution result was lost due to context management truncation.',
>   },

### 13. technique: Inline images and other binary blobs in history are written to a per-session file and replaced by a one-line text stub giving MIME type, size and path.
file: `packages/core/src/context/processors/blobDegradationProcessor.ts`
>           newText = `[Multi-Modal Blob (${payload.inlineData.mimeType}, ${mb}MB) degraded to text to preserve context window. Saved to: ${filePath}]`;

### 14. technique: Self-calibrating token estimate: a chars-per-token heuristic is scaled by a weight learned from API-reported usage (overhead subtracted) via EMA with rate 0.2, per-turn step capped at 0.15, weight clamped to 0.5-2.0; optional exact counts flag deviations above 20%.
file: `packages/core/src/context/utils/adaptiveTokenCalculator.ts`
>     this.learningRate = config?.learningRate ?? 0.2;
>     this.maxStep = config?.maxStep ?? 0.15;
file: `packages/core/src/context/utils/adaptiveTokenCalculator.ts`
>     const actualGraphTokens = Math.max(0, actualTokens - overheadTokens);
file: `packages/core/src/context/utils/adaptiveTokenCalculator.ts`
>     this.learnedWeight = Math.max(0.5, Math.min(newWeight, 2.0));
file: `packages/core/src/context/utils/tokenCalibration.ts`
>       const tolerance = Math.max(exactTokens, estimatedTokens) * 0.2; // 20% tolerance

### 15. technique: Per-prompt least-privilege guard (Conseca): a flash model turns the user prompt and tool list into per-tool allow/deny/ask_user policies with constraints, cached per prompt; each tool call is checked against it by a second flash call. It allows by default when the generator is missing.
file: `packages/core/src/safety/conseca/policy-generator.ts`
> Your primary goal is to enforce the principle of least privilege. The policies you create should be as restrictive as possible while still allowing the main LLM to complete the user's requested task.
file: `packages/core/src/safety/conseca/conseca.ts`
>     if (this.activeUserPrompt === userPrompt && this.currentPolicy) {
>       return this.currentPolicy;
>     }
file: `packages/core/src/safety/conseca/policy-enforcer.ts`
> You are a security enforcement engine. Your goal is to check if a specific tool call complies with a given security policy.
file: `packages/core/src/safety/conseca/policy-enforcer.ts`
>   if (!contentGenerator) {
>     return {
>       decision: SafetyCheckDecision.ALLOW,

### 16. technique: Plan mode is enforced by tool policy, not prompt: only read, search, research sub-agents and ask_user are allowed, and write_file/replace are allowed only for .md files under the session plans directory via an argument regex.
file: `packages/core/src/policy/policies/plan.toml`
> # Allow write_file and replace for .md files in the plans directory (cross-platform).
file: `packages/core/src/policy/policies/plan.toml`
> argsPattern = "\\x00\"file_path\":\"[^\\\"]+[\\\\/]+\\.gemini[\\\\/]+tmp[\\\\/]+[\\w-]+[\\\\/]+[\\w-]+[\\\\/]+plans[\\\\/]+[\\w-]+\\.md\"\\x00"
file: `docs/cli/plan-mode.md`
> Plan Mode enforces strict safety policies to prevent accidental changes.

### 17. technique: Sub-agents get a cloned tool registry with agent tools removed, so a sub-agent can never call another sub-agent even with a wildcard grant; its history stays out of the parent's context.
file: `packages/core/src/agents/local-executor.ts`
>       // Check if the tool is an agent tool to prevent recursion.
>       // We do not allow agents to call other agents.
>       if (tool.kind === Kind.Agent) {
>         return;
>       }
file: `docs/core/subagents.md`
> - **Independent history:** The subagent's conversation history does not bloat
>   the main agent's context.

### 18. technique: Mid-task user steering is wrapped in tags and paired with an instruction to classify it (add, modify, cancel task, or extra context) and apply minimal-diff changes to the active plan, while a fast model acknowledges it immediately.
file: `packages/core/src/utils/fastAckHelper.ts`
>   'Internal instruction: Re-evaluate the active plan using this user steering update. ' +
>   'Classify it as ADD_TASK, MODIFY_TASK, CANCEL_TASK, or EXTRA_CONTEXT. ' +
>   'Apply minimal-diff changes only to affected tasks and keep unaffected tasks active. ' +
>   'Do not cancel/skip tasks unless the user explicitly cancels them. ' +
file: `docs/cli/model-steering.md`
> 1.  **Immediate acknowledgment:** It uses a small, fast model to generate a
>     one-sentence acknowledgment so you know your hint was received.

### 19. technique: Skill extraction from past sessions defaults to no skill and passes five STOP questions (not already known to a competent agent, not covered, concrete procedure, strong recurrence evidence, broader than one incident), reading at least two sessions.
file: `packages/core/src/agents/skill-extraction-agent.ts`
>     '1. "Is this something a competent agent would NOT already know?" If no, STOP.',
>     '2. "Does an existing skill (listed below) already cover this?" If yes, STOP.',
>     '3. "Can I write a concrete, step-by-step procedure?" If no, STOP.',
>     '4. "Is there strong evidence this will recur for future agents in this repo/workflow?" If no, STOP.',
>     '5. "Is this broader than a single incident (one bug, one ticket, one branch, one date, one exact error)?" If no, STOP.',
file: `packages/core/src/agents/skill-extraction-agent.ts`
>     '   conversation. Confirm the workflow was actually repeated and validated. Read at least',
>     '   two sessions unless the candidate is clearly a stable recurring repo lifecycle workflow.',

### 20. idea: Fix a failing agent eval by changing tool descriptions or the system prompt, stated as a general engineering principle rather than a forbidden-syntax list; changing the test prompt is a last resort, since making it easier loses fidelity.
file: `.gemini/skills/behavioral-evals/references/fixing.md`
>     - Changing the test prompt is a **last resort** (prompts are often vague by
>       design).
>     - **Warning**: Do not lose test fidelity by making prompts too direct/easy.
file: `.gemini/skills/behavioral-evals/references/fixing.md`
>       - **Principle**: Instead of creating "forbidden lists" for specific syntax
>         (e.g., "Don't use `Object.create()`"), formulate a broader engineering
>         principle that covers the underlying issue (e.g., "Prioritize explicit
>         composition over hidden prototype manipulation"). This improves
>         steerability across a wider range of similar scenarios.
file: `.gemini/skills/behavioral-evals/references/fixing.md`
>     - **Enhancements**: Loops perform best with direct prompts, fewer irrelevant
>       tools, low goal density, and minimal low-value/irrelevant context.

### 21. instance: Eval promotion to the PR-gating suite requires 100% passes over the last 7 nightly runs, 3/3 on every enabled model; a fix that passes 2/3 locally may be inherent noise (unmeasured).
file: `.gemini/skills/behavioral-evals/references/promoting.md`
> 2.  **Assess Stability**: Identify tests that pass **100% of the time** across
>     ALL enabled models over the **last 7 nightly runs** in a row.
>     - _100% means the test passed 3/3 times for every model and run._
file: `.gemini/skills/behavioral-evals/references/fixing.md`
> 4.  **Flakiness Rule**: If it passes 2/3 times, it may be inherent noise
>     difficult to improve without a structural split.

### 22. technique: Triage-agent eval built from merged human PRs: an LLM writes a golden spec from the issue and PR diff, pruning opportunistic refactor files; a judge without codebase access scores 4 criteria on a 0 to 2 scale plus a binary human-PR match.
file: `tools/caretaker-agent/evals/triage/helpers/generate_golden_spec.md`
> **STRICT PRUNING RULE:** You MUST PRUNE all secondary refactoring files from
> `files_to_modify`. Keep ONLY the primary target source file(s) directly
> responsible for resolving the reported bug.
file: `tools/caretaker-agent/evals/triage/judge.md`
> ground-truth Golden Workable Spec using a 4-criterion Rubric rated on a 0 to 2
> scale.
file: `tools/caretaker-agent/evals/triage/judge.md`
> STRICT GROUND-TRUTH RULE: You do NOT have access to the codebase. Evaluate the
> candidate spec STRICTLY by comparing its contents against the Golden Spec
> target.

### 23. technique: Self-improving repo bot splits a deterministic 30-minute reflex layer from a daily agentic layer; the agent proposes one change per run, a separate critique agent fixes or rejects it, and the workflow publishes only if output has [APPROVED] and no [REJECTED].
file: `tools/gemini-cli-bot/README.md`
> - **Frequency**: 30-minute cron (`.github/workflows/gemini-cli-bot-pulse.yml`).
file: `tools/gemini-cli-bot/brain/scheduled.md`
> You are STRICTLY FORBIDDEN from proposing or implementing more than one
> improvement or fix per run.
file: `tools/gemini-cli-bot/.gemini/skills/critique/SKILL.md`
> - **Reject if unsure:** If you are even slightly unsure the solution is good
>   enough, if the changes are too annoying, spammy, or degrade the developer
>   experience and cannot be easily fixed, you must output the exact magic string
>   `[REJECTED]` at the very end of your response.
file: `.github/workflows/gemini-cli-bot-brain.yml`
>             if [ "${PIPESTATUS[0]}" -eq 0 ] && grep -q "\[APPROVED\]" critique_output.log && ! grep -q "\[REJECTED\]" critique_output.log; then

### 24. instance: Bot memory is one structured markdown file (task ledger, hypothesis ledger, append-only decision log) kept to the latest 50 tasks and 20 decisions; workers get relevant ledger sections in their prompt but only the orchestrator may write memory (unmeasured).
file: `tools/gemini-cli-bot/.gemini/skills/memory/SKILL.md`
>   - **Task Ledger**: Keep only the most recent 50 tasks.
>   - **Decision Log**: Keep only the most recent 20 entries.
file: `tools/gemini-cli-bot/.gemini/skills/memory/SKILL.md`
> 3.  **Read-Only Restriction (Mandatory)**: The Worker is STRICTLY FORBIDDEN from
>     writing to or updating `lessons-learned.md`. It must only return its
>     findings and proposed updates to the Orchestrator, which remains the sole
>     authority for state preservation.

### 25. instance: Skill progressive disclosure in three levels: name and description always in context (about 100 words), SKILL.md body loaded on trigger (under 5k words), bundled resources loaded as needed; match instruction specificity to task fragility (unmeasured).
file: `docs/cli/skills-best-practices.md`
> 1.  **Metadata (name + description)**: Always in context (~100 words).
> 2.  **`SKILL.md` body**: Loaded only after the skill triggers (<5k words).
> 3.  **Bundled resources**: Loaded only as needed by the model.
file: `docs/cli/skills-best-practices.md`
> - **Low freedom (specific scripts, few parameters)**: Use when operations are
>   fragile and error-prone, or a specific sequence MUST be followed.

### 26. instance: Gemini CLI's behavioral-eval guide asks for small evals (its good example has 2-3 files) that fail before the prompt or tool change: observe a failure, reproduce it reliably, change, then confirm it passes (unmeasured)
file: `evals/README.md`
> - **Maintainable Size**: Evals should be small enough to reason about and
>   maintain. We probably can't check in an entire repo as a test case, though
>   over time we will want these evals to mature into more and more realistic
>   scenarios.
>   - _Good_: A test setup with 2-3 files (e.g., a source file, a config file, and
>     a test file) that isolates the specific behavior being evaluated.
>   - _Bad_: A test setup containing dozens of files from a complex framework
>     where the setup logic itself is prone to breaking.
file: `evals/README.md`
> - **Fail First**: Have tests that failed before your prompt or tool change. We
>   want to be sure the test fails before your "fix". It's pretty easy to
>   accidentally create a passing test that asserts behaviors we get for free. In
>   general, every eval should be accompanied by prompt change, and most prompt
>   changes should be accompanied by an eval.
>   - _Good_: Observing a failure, writing an eval that reliably reproduces the
>     failure, modifying the prompt/tool, and then verifying the eval passes.
>   - _Bad_: Writing an eval that passes on the first run and assuming your new
>     prompt change was responsible.
decision: evaluation/8 (supports): States the reason for turning observed failures into cases (a fresh eval often asserts behaviour the agent already had) and a size bound that keeps cases comparable.
