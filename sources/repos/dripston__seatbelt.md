---
repo: dripston__seatbelt
url: https://github.com/dripston/seatbelt
commit: 03a68b621d2e84f5a8a9b0d3fd32258c2a57abb7
studied: 2026-11-16
files_read: [README.md, CHANGELOG.md, skills/rule-guard/SKILL.md, hooks/hooks.json, scripts/session-start.js, scripts/depth-check.js, scripts/guard-check.js, scripts/lib/depth-decision.js, scripts/lib/select-content.js, scripts/lib/estimate-transcript-tokens.js, scripts/lib/load-config.js]
---
A Claude Code plugin that re-injects a project's CLAUDE.md/AGENTS.md rules into context after compaction, on resume and at context depth, and raises a permission "ask" before shell commands that match user-tagged rules.

## Items

### 1. technique: Re-inject standing rules on compaction and resume (not cold start), and at estimated depth: first at 100000 tokens, then every 50000, at least 10 turns apart.
file: `scripts/session-start.js`
> // Per DESIGN.md: only re-inject on compact/resume, not plain "startup"
> // (rules are already fresh at cold start, so injecting there would just
> // be noise) and not "clear"/"fork" (out of scope for v1).
> const TRIGGER_SOURCES = new Set(['compact', 'resume']);
file: `scripts/lib/load-config.js`
> const DEFAULTS = {
>   firstFire: 100000,
>   interval: 50000,
>   mode: 'auto',
>   maxInjectTokens: 1500,
>   minTurnsBetween: 10,
> };
file: `scripts/lib/depth-decision.js`
>   if (state.lastFiredTokens === 0) {
>     // Never fired yet this session: fire once we cross firstFire.
>     return estimatedTokens >= config.firstFire;
>   }
>
>   // Already fired at least once: fire again once we've moved a full
>   // interval past the last fire point.
>   return estimatedTokens >= state.lastFiredTokens + config.interval;

### 2. technique: Budgeted rule selection for re-injection: whole file if under 1500 tokens, else only user-marked critical blocks, else the 40-line window with the densest list/heading lines plus a truncation note.
file: `scripts/lib/select-content.js`
>  * - 'auto': full content if under maxInjectTokens; otherwise the critical
>  *   blocks if any exist; otherwise the first DEFAULT_FIRST_LINES lines of
>  *   the primary file plus a truncation note. Nothing if no file exists.
file: `scripts/lib/select-content.js`
>     const budget = typeof maxInjectTokens === 'number' && maxInjectTokens > 0 ? maxInjectTokens : 1500;
file: `scripts/lib/select-content.js`
>  * Smarter truncation fallback for large files with no critical block.
>  * Instead of blindly returning the first N lines, this finds the region
>  * of the file with the highest density of list-item / heading lines
>  * (which is where rules are most likely to live) and returns a window
>  * around that region.
file: `scripts/lib/select-content.js`
> const DEFAULT_FIRST_LINES = 40;

### 3. technique: Context depth is estimated cheaply from the transcript file's size at ~4 characters per token (exact read only under 2MB), good enough for a threshold decision.
file: `scripts/lib/estimate-transcript-tokens.js`
> const EXACT_READ_MAX_BYTES = 2 * 1024 * 1024; // 2MB
file: `scripts/lib/select-content.js`
> // ~4 chars per token: a coarse but dependency-free estimate, adequate for
> // a threshold decision (not for exact billing/context math).
> const CHARS_PER_TOKEN = 4;

### 4. finding: A byte-size depth estimate is fooled by the compaction summary itself: two one-word messages plus one compact measured ~118K estimated tokens from a ~190KB summary, double-firing; fixed by resetting depth state on compact only.
file: `scripts/session-start.js`
>   // load — firing an extra, misleading "still deep" re-injection on the
>   // very next prompt even in an otherwise short session. Confirmed live:
>   // a session with two one-word messages and one compact still measured
>   // ~118K estimated tokens purely from the ~190KB compaction summary.
file: `scripts/session-start.js`
>   if (source === 'compact' && sessionId) {
>     clearState(sessionId);
>   }
limits: a single live reproduction session; no model or version stated.

### 5. technique: Injected context is framed as plain project information, not a directive envelope ("SYSTEM:", "you must"), because the harness's prompt-injection defenses flag directive-styled hook text and surface it as a warning instead of using it.
file: `scripts/session-start.js`
> // Plain project information, not a directive envelope: Claude Code's
> // prompt-injection defenses can flag hook text framed as an out-of-band
> // system command ("SYSTEM:", "you must", "IMPORTANT INSTRUCTION"), which
> // surfaces the text to the user as a warning instead of using it as
> // context. This phrasing was tested live and does not trigger that
> // warning.
> function formatContext(text) {
>   return [
>     'Project rules from CLAUDE.md/AGENTS.md:',
>     '',
>     text,
>     '',
>     '(This context was just re-injected by the seatbelt plugin, not read fresh by you.)',
>   ].join('\n');
> }

### 6. technique: A pre-tool hook matches shell commands against literal/wildcard patterns the user attached to rules and returns a permission "ask" naming the rule, never "deny"; it covers the case where the rule is in context but ignored.
file: `scripts/guard-check.js`
>   const output = {
>     hookSpecificOutput: {
>       hookEventName: 'PreToolUse',
>       permissionDecision: 'ask',
>       permissionDecisionReason: `[seatbelt] Heads up — this command matches your rule: "${matched.text}"`,
>     },
>   };
file: `CHANGELOG.md`
> **Added a fourth trigger: guard-match nudging.** Re-injection addresses one failure mode (a rule falls out of context). It doesn't address a different one: the model can have the rule in context and still act against it — quoting a rule proves it loaded, not that it's still governing behavior.

### 7. finding: A general "dangerous command" classifier was cut after its recall on unseen tools came out 12%, then 60%, then 40% across three independent blind holdout tests, even with 0% false positives.
file: `README.md`
> seatbelt used to try classifying which Bash commands were "dangerous" in general. It doesn't anymore, and here's the honest reason: two rounds of blind-tested detection work found recall on unfamiliar tools was unstable and ecosystem-dependent — **12% → 60% → 40%** across three independent holdout tests, even with 0% false positives. That's not a foundation to ship a safety claim on, so it was cut.
limits: three holdout tests; test sizes, models and details are only on the `archive/enforcement` branch, not in this checkout.

### 8. finding: Rule re-injection was verified correct but showed no measurable improvement in rule-following at depth: a null result in real test runs.
file: `README.md`
> - **Doesn't yet have a clean adherence measurement.** Re-injection is verified and tested for correctness. Whether it measurably improves rule-following at depth produced a null result in real test runs, not a clear signal either way — this is the mechanism the theory needs, proven correct, not proven effective.
limits: number of runs, model and task not stated; authors call it "not a clear signal either way".

### 9. instance: Hook tool-name matchers can silently go inert when the harness swaps tools (Bash routed to a tool named PowerShell on Windows without Git Bash); found only by live end-to-end checks, not unit tests. (unmeasured)
file: `CHANGELOG.md`
> `guard-check.js`'s hook registration matched only `"Bash"`, so on any such machine the `PreToolUse` dispatcher never invoked the script at all: completely inert, silently, exactly the failure mode this project exists to prevent.
