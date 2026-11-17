---
repo: navels__neal
url: https://github.com/navels/neal.git
commit: bde590b3a94c88e22b4946168ceb4dc116f4def3
studied: 2026-11-16
files_read: [README.md, AGENTS.md, CHANGELOG.md, docs/architecture.md, docs/review-convergence.md, docs/prompt-evals.md, docs/compatible-models.md, src/neal/providers/registry.ts, src/neal/providers/input-budget.ts, src/neal/providers/openai-compatible-tools.ts, src/neal/providers/liveness.ts, src/neal/prompts/review-doctrine.ts, src/neal/context/reviewer-context.ts, src/neal/adjudicator/planning.ts, src/neal/adjudicator/execute.ts, src/neal/adjudicator/consultant.ts, src/neal/config.ts, test/prompt-render-integrity.test.ts]
---
A TypeScript CLI that runs a plan-driven planner/coder/reviewer loop over a repository: a plan is refined into scopes, each scope is coded from a fresh context and reviewed by a read-only reviewer (ideally another vendor), stuck runs go to a bounded consultant, and all state persists for resume.

## Items

### 1. instance: (unmeasured) Coder and reviewer run on different vendors so a second model's blind spots check the first; the coder restarts from fresh context per scope to avoid drift, while the reviewer keeps its context across scopes.
file: `README.md`
> - **The coder and reviewer run on different vendors.** The review is genuinely adversarial: a second model with its own blind spots checks the first, instead of one model grading its own work.
> - **Each scope starts the coder from a fresh context.** A long plan doesn't drift the way a single agent does as its context fills up.
file: `README.md`
> - each scope is run through the coder/reviewer loop with the coder starting with a fresh context and the reviewer keeping its context from scope to scope

### 2. technique: Reviewer read-only enforced at provider registration, not by prompt: any provider whose reviewer capability declares write or shell access throws when the registry is listed.
file: `src/neal/providers/registry.ts`
> export function assertStructuredAdvisorReadOnly(definition: NealProviderDefinition): void {
>   const capability = definition.capabilities['structured-advisor'];
>   if (!capability.supported) {
>     return;
>   }
> 
>   const { write, shell } = capability.toolAccess;
>   if (write || shell) {

### 3. technique: Review-loop convergence: plan-review findings are classed plan_correctness or verification_hardening; from round 3 on, a first-occurrence hardening finding is banked as recorded debt instead of forcing another revision round; correctness or repeated findings always force a round.
file: `src/neal/adjudicator/planning.ts`
>     const isHardening = finding.findingClass === 'verification_hardening';
>     const firstOccurrence = minRoundByCanonical.get(finding.canonicalId) === args.round;
>     const convertible = args.atCap
>       ? isHardening
>       : isHardening && firstOccurrence && args.round >= args.debtRoundThreshold;
file: `src/neal/config.ts`
>     plan_review_debt_round_threshold: 3,
file: `docs/review-convergence.md`
> real runs: long negotiations that keep re-litigating verification strength after
> the plan is already correct, and runs that terminally fail when a coder
> legitimately needs author input it must not fabricate.

### 4. technique: Stuck-loop detection by canonical finding id: a finding that is blocking in 3 or more distinct review rounds counts as reopened and blocks the run instead of looping; a window check also flags repeated unresolved blocking sets.
file: `src/neal/adjudicator/execute.ts`
>   for (const [canonicalId, rounds] of roundsByCanonical.entries()) {
>     if (rounds.size >= 3) {
>       return canonicalId;
>     }
>   }
file: `docs/review-convergence.md`
> The convergence block keeps precedence at the cap too: a re-opened
> (`getReopenedCanonical`, ≥3 blocking rounds of one canonical) or stalled
> (`hasRepeatedUnresolvedBlockingCanonicals`) finding, *even hardening-class*,
> terminal-blocks rather than converting.

### 5. technique: Input-budget preflight: before any SDK call, a prompt over the role's maxInputChars is rejected as a non-retryable input_too_large error naming the 3 largest `## ` sections, so it never burns retries and the operator knows what to shrink.
file: `src/neal/providers/input-budget.ts`
> // Provider-agnostic input-budget preflight. An adapter whose role capabilities
> // declare `maxInputChars` calls `assertPromptWithinInputBudget` at the top of
> // its turn/round entry points, so every call site is covered without per-site
> // wiring and an over-limit prompt never reaches the SDK. The thrown error is a
> // non-retryable `input_too_large` whose message names the prompt size, the
> // limit, and the three largest sections;
file: `src/neal/providers/input-budget.ts`
> const REPORTED_SECTION_COUNT = 3;

### 6. technique: Self-owned tool loop guardrails: every path argument is jailed to the repo lexically and via realpath against symlinks, every tool result is cut to 16 KiB with an explicit marker, and tool errors return as results so the model can self-correct; the shell tool stays unsandboxed.
file: `src/neal/providers/openai-compatible-tools.ts`
>  * - every `path` argument resolves inside `rootDir`: lexically
>  *   (resolveJailedPath) and against symlink escapes via realpath comparison
>  *   (resolveExistingJailedPath / resolveWritableJailedPath);
>  * - every tool result is truncated to 16 KiB with an explicit marker;
>  * - tool errors are returned as tool results (never thrown out of the loop)
>  *   so the model can self-correct.
>  *
>  * Trust level note: path-jailing tool arguments does not sandbox the `run`
>  * tool — shell commands execute with the same trust as vendor writers.
file: `src/neal/providers/openai-compatible-tools.ts`
> export const RESULT_BYTE_LIMIT = 16 * 1024;

### 7. technique: Bounded reviewer context packet: run history is rendered for the reviewer with caps of 12 completed scopes, 24 findings and 20 changed files per scope, with the full list left in run state and an explicit count when cut.
file: `src/neal/context/reviewer-context.ts`
> const COMPLETED_SCOPE_LIMIT = 12;
> const FINDING_LIMIT = 24;
> // Files listed per completed scope. The full list stays in RUN_STATE.json;
> // the packet carries enough for the reviewer to see which files an earlier
> // scope owned, with an explicit count when the list is cut.
> const COMPLETED_SCOPE_CHANGED_FILE_LIMIT = 20;

### 8. technique: Adversarial reviewer prompt: treat the coder's work as hostile input, try to falsify before crediting, do not anchor on the coder narrative or prior acceptance, and verify in the repo rather than infer from diff absence.
file: `src/neal/prompts/review-doctrine.ts`
>     `Treat ${context.reviewSubject} as hostile input. Try to falsify ${falsificationTarget} before you ${creditPhrase}.`,
>     `Do not anchor on ${claimSources} when judging ${judgmentTarget}. Those are convergence signals, not proof that ${proofTarget}.`,
file: `src/neal/prompts/review-doctrine.ts`
>       'A diff shows only changed hunks; declarations such as imports, struct fields, or helpers may exist in unchanged parts of the file. Absence from the diff is not evidence of absence from the repository — open the affected file with your read tools and verify before claiming a missing import or missing declaration.',

### 9. technique: Prompt versioning by render hash: each prompt spec records a version and SHA of its rendered output; a test fails when the rendered prompt changes without a version bump, and reviewer-prompt changes need before/after recall numbers from a labeled diff fixture set.
file: `docs/prompt-evals.md`
> Every registered `PromptSpec` carries an integer `version` and an in-source
> changelog, and each render fixture records the version and a `renderSha` of the
> prompt it pinned. The render-integrity contract test fails when a spec's
> rendered output changes without a version bump.
file: `test/prompt-render-integrity.test.ts`
>   test('perturbing any enumerated authored-instruction branch breaks the contract without a version bump', () => {
file: `docs/prompt-evals.md`
> Matching is coarse on purpose: a finding counts for a label when they name the
> same **file**. It measures "did the reviewer flag the right file", not "did it
> describe the exact defect". Do not over-read the absolute numbers. Read the
> **delta** between two prompt versions on the same fixtures.

### 10. finding: Model compatibility sweep over a 90-model OpenRouter pool for planner/coder/reviewer roles: 44 compatible in all roles, 10 borderline, 36 incompatible (fail the provider handshake, mostly small models or endpoints without tool use).
file: `docs/compatible-models.md`
> > **Last updated:** 2026-07-20 · **Reference:** `openai-codex` (gpt-5.5) · **Pool:** 90 OpenRouter models
file: `docs/compatible-models.md`
> ## Compatible (44) - verified across all roles
file: `docs/compatible-models.md`
> ## Borderline - re-run candidates (10)
file: `docs/compatible-models.md`
> ## Incompatible (36) - fail the provider handshake
file: `docs/compatible-models.md`
> - **Single-run results are noisy at the margin.** Fail-only-once models were
>   re-confirmed once. Results below note where a verdict flipped on re-run.
limits: compatibility not skill ("a PASS means the model can drive neal's loop on the trivial bundled fixtures in that role"); coder 2, reviewer 2 pairs, planner 1 fixtures; single runs, fail-once models re-run once; scoring criterion changed from 2026-06-18 sweeps, not comparable; sweep dated 2026-07-20.

### 11. idea: Agent-loop cost accounting must price cached input separately: loops resend the whole conversation each turn so most input is cached, and billing it at the full rate overstated input cost about 3.6 times on an 80%-cached turn.
file: `CHANGELOG.md`
> - OpenAI-compatible runs overstated cost. The AI SDK reports cached input as
>   `inputTokenDetails.cacheReadTokens`, and the cost math never read it, so
>   every cached token was billed at the full input rate. Agent loops resend the
>   whole conversation each turn, so most input is cached: on an 80%-cached turn
>   with cached input priced at a tenth of the full rate, the input cost came out
>   about 3.6 times too high.
