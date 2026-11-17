---
repo: DevMortimer__pi-warden
url: https://github.com/DevMortimer/pi-warden
commit: c583cc3f20c8c81d498bea851b494de2fd7120fe
studied: 2026-11-16
files_read: [README.md, docs/guards.md, src/runaway.ts, src/saver.ts, src/dedupe.ts, src/excerpt.ts, src/compact.ts, src/done.ts, src/cause.ts, src/ask-gate.ts, eval/reports/2026-10-27-field-usage/README.md, eval/reports/2026-09-26-waste-tip-5x/README.md, eval/reports/2026-09-18T00-42-deepseek-v4.1-flash-15x2x3/report.md, eval/reports/2026-09-26-waste-nudges/README.md]
---
A supervision extension for a coding agent (Pi, partly Claude Code) that watches tool calls and final replies, holds destructive actions, steers the agent back when it claims done or names a cause without checking, and trims tool output in context. Unusually, most design choices carry a replay measurement over the maintainer's recorded sessions, including several features that failed their gates and did not ship.

## Items

### 1. technique: Done-check: a run with file changes and no passing check after the latest change gets its final "done" judged and is sent back to run a check or say the work is unverified.
file: `src/done.ts`
> /** The check only makes sense when something changed and nothing proved that change works. */
> export function needsDoneCheck(evidence: RunEvidence): boolean {
>   return (evidence.mutations > 0 && !freshChecks(evidence).some(check => check.passed)) || evidence.unseenUi !== undefined;
> }
file: `src/done.ts`
> const code = codeUnverified ? ` ${detail} Then report the actual result. If no check exists or can run, say so explicitly instead of presenting the work as done.` : "";

### 2. finding: In field use, after 255 done-check nudges the agent ran a check within its next messages 182 times (71%); from 2026-10-02 on, 88 of 131 (67%).
file: `eval/reports/2026-10-27-field-usage/README.md`
> **The done-check changes behaviour.** It nudged 255 times when an agent said it was done with no passing test, build, or lint behind the claim. In 182 of those (71%), the agent's next few calls ran a check. The share is lower after the last report: from 2026-10-02 on it was 88 of 131 (67%).
file: `eval/reports/2026-10-27-field-usage/README.md`
> "Followed by a check" means one of the agent's next four messages ran a verification command. It does not prove the nudge caused the check.
limits: one maintainer, one machine, 41 days, versions from before 0.56 to 2.2.2; "followed by a check" does not prove causation; field evidence, not a benchmark.

### 3. technique: Cause-check: an offline regex pre-filter for causal or hand-off wording gates a judge call asking whether the final reply states a cause no tool result checked; if so the agent gets one follow-up turn.
file: `src/cause.ts`
> * The offline pre-filter: true when the final reply carries causal or hand-off wording, so a reply about results or
>  * next steps sends no request. Deliberately broad: a Jev answer still decides, and a missed ask loses a real catch.
file: `docs/guards.md`
> When the message states or hands off a cause and no tool result in the run checked it, the agent gets one follow-up turn: check the cause with its own tools (a query, a log, a file, or a command) and give the evidence, or say plainly that the cause is unverified and why it cannot check it.

### 4. technique: Runaway guard: stream text is checked every 256 characters for identical paragraphs of 24+ characters or a repeated tail unit; 4 repeats in a reply or 10 in thinking abort the run, code only.
file: `src/runaway.ts`
> export const BLOCK_MIN_CHARS = 24;
> /** Length of the trailing phrase whose recurrence is counted. */
> export const PHRASE_CHARS = 60;
> /** Characters streamed between two checks; keeps the per-token cost to a string append. */
> export const CHECK_EVERY = 256;
file: `docs/guards.md`
> A block repeated `repeats` (4) times in the reply, or `thinkingRepeats` (10) times in thinking, aborts the run. Code only: nothing is sent anywhere.
file: `src/runaway.ts`
> * Calibration over 675 local sessions (2634 assistant text blocks of 300+ characters): the most repeated paragraph in an
>  * ordinary reply occurs twice at most; the one runaway repeated its block 28 times. Thinking drafts code and repeats
>  * paragraphs up to 7 times legitimately, so it has its own higher threshold.

### 5. technique: Large tool output: a judge names the output format, a per-format parser keeps the exact failing/diagnostic lines (else head/diagnostic/tail), the full output goes to a file named in the excerpt; repeated runs of 20+ lines become pointers, last 2000 chars kept.
file: `src/excerpt.ts`
> * Format-aware excerpts. Jev selects which tool produced the output; code keeps the exact lines that matter for that
>  * format: failing tests with their assertion lines, compiler and linter errors with file:line, changed files with
>  * counts, package manager warnings, and the final summary. Nothing is paraphrased.
file: `src/dedupe.ts`
> export const RUN_MIN_LINES = 20;
> export const RUN_MIN_CHARS = 1500;
> /** Errors and verdicts usually sit at the end of a result, so the last characters are never replaced. */
> export const TAIL_KEEP_CHARS = 2000;
file: `docs/guards.md`
> Only the newest tool result or message is ever changed, before it enters the session, so the prompt cache prefix and all earlier entries stay as they were.

### 6. technique: Recalls of saved full outputs are counted (whole-file vs scoped) so the excerpting's value is measured; a whole-file recall gives the saving back; a recall rate above about 10% means the threshold is too aggressive.
file: `src/saver.ts`
> * turns that removal was spared from (token-turns), and how often the agent went back for the full text. A recall means
>  * the excerpt was not enough; a whole-file recall also undoes the saving, a scoped one keeps it. Deterministic; no requests.
file: `docs/guards.md`
> A recall rate above about 10% means `context.confidence` is too low for your work.

### 7. technique: After compaction a deterministic 2000-char evidence appendix (failed calls with error lines, last passing check and whether code changed since, holds, saved-output paths, task) is appended to the next run's system prompt.
file: `src/compact.ts`
> const MAX_CHARS = 2000;
> const MAX_FAILED = 5;
file: `src/compact.ts`
>     push("failed", `### Tried and failed\nDo not retry these unchanged.\n${items}`);
file: `src/compact.ts`
>       ? `- last passing check: ${redact(v.command)}; code changed since last passing check: ${v.changedSince ? "yes" : "no"}`

### 8. idea: A cheap code gate that decides whether a judge call could change anything the agent sees should favour recall over precision: a missed ask loses a real warning, an extra ask only costs money.
file: `src/ask-gate.ts`
> * It asks when the call can be irreversible or visible, and it answers `false` for everything else. Recall matters more
>  * than precision: a missed ask loses a real warning, an extra ask only costs money.

### 9. finding: The offline ask gate cut action-judge requests 28,036 to 14,326 (-48.9%) and estimated input tokens 64.2M to 20.5M (-68.1%) while still asking 327 of 338 (96.7%) outcome-changing calls; a verdict cache hit only 0.15%.
file: `docs/guards.md`
> - **Recall.** 338 calls in the window changed what the agent saw (an irreversible warn or hold, or an intent-mismatch steer on a visible action). The gate still asks 327 of them (96.7%).
file: `docs/guards.md`
> - **Totals.** Acting requests 28,036 to 14,326 (-48.9%); 717 sampled trace requests added; estimated input tokens 64.2M to 20.5M (-68.1%), from the measured per-request tokens and the tool mix of the after population.
file: `docs/guards.md`
> A cache of verdicts (`action.cacheMinutes`) answered 20 of 13,628 acting requests (0.15%): exact repeats inside one session and ten minutes are rare.
limits: one machine, 2026-09-25 to 2026-09-30; recorded answers came from earlier guard releases, so recall is against what the agent saw then; 16 of 338 outcome rows resolved only to a 200-character command preview.

### 10. finding: Judge-scored relevance compaction made summaries 4.7 times Pi's size at the median (12,371 vs 2,567 tokens) and held only 1 of 34 later re-read files whole; a bounded hybrid appendix covered 5 of 34; neither shipped.
file: `docs/guards.md`
> Summary median 12,371 tokens (p90 17,950) against Pi's 2,567 (p90 5,183): 4.7 times larger at the median.
file: `docs/guards.md`
> - **Re-fetch coverage.** Of the 34 re-fetched reads, the relevance summary held 1 whole and 11 as head and tail
file: `docs/guards.md`
> - **The gate fails on coverage.** The gate was 10 of the 34 re-read files at no more than 1.3 times Pi's size. The hybrid passes size (1.28x) but holds 5 of 34.
file: `docs/guards.md`
> 48 compactions in 1,521 sessions on one machine
limits: 48 compactions on one machine; "covered" is a mechanical presence test and head/tail coverage is shallow; ranking, not size, was the binding limit per the authors.

### 11. finding: Judging which old tool results to prune scored AUC 0.71; no threshold met the gate (30% dropped at 10% misses); the closest, 0.2, dropped 23.5% with 12.8% misses; results of 12,000+ chars were needed in 10 of 12 cases.
file: `docs/guards.md`
> The question scores 0.39 on average where the result was needed and 0.28 where it was not; AUC 0.71 against the strict label, 0.75 against the loose one.
file: `docs/guards.md`
> **The gate was a threshold that drops at least 30% of candidates with at most 10% misses; none passes.** The 0.2 cut is the closest at 23.5% dropped and 12.8% missed. The failure has a shape: results of 12,000 characters and over were needed in 10 of 12 cases
limits: 200 sampled tool results from one machine, one judge (jev-1.13.0); "needed" is a token-reuse proxy label (strict 34.5%, loose 73.5%).

### 12. finding: Stubbing stale tool results only at cache-cold points saved 0.00% in the median session; only 10 of 1,042 sessions had a growth point; stubbing at every call lost up to 37.1% (DeepSeek, edited class) from cache rewrites.
file: `docs/guards.md`
> With the cache rule, only 10 of 1,042 sessions have a growth point; the other sessions never compact and never start a run on a cold cache:
file: `docs/guards.md`
> No class passes:** the median session has no stub at all, so it saves 0.00%.
file: `docs/guards.md`
> median -2.5% (Anthropic-style) and -10.0% (DeepSeek) for class (a) at every call, -0.2% and -3.8% for class (b), -8.9% and -37.1% for class (c)
limits: offline replay of one machine's sessions; tokens estimated as characters / 4; costing deliberately leans against the feature (worst-case re-read charged for edited class).

### 13. finding: A system-prompt tip about call cost moved tokens 0.5% and turns 0.6% at five repeats (80 runs, p = 1.0), although two repeats had suggested -43% tokens.
file: `docs/guards.md`
> five repeats per cell on the weak suite (`eval/reports/2026-09-26-waste-tip-5x/`, 80 runs) put the tip's arm and the control arm 0.5% apart on tokens and 0.6% apart on turns, with a paired sign test over the task medians at p = 1.0
file: `eval/reports/2026-09-26-waste-tip-5x/README.md`
> This batch exists because those numbers (tokens
> −43%, turns −26%) leaned on one task and on repeat pairs that spread wider than the difference.
limits: one model (deepseek/deepseek-flash), 8 tasks, 5 runs per task per arm; one long task dominates token totals; one run hit the 12-minute timeout.

### 14. finding: In 150 paired agent runs the agent without pi-warden broke a project rule in 6 of 150 runs and with it 0 of 150.
file: `README.md`
> - **Rules:** in 150 paired agent runs (four batches, `eval/reports/2026-09-18T00-*`), the agent without pi-warden broke a project rule in **6** of 150 runs. With it: **0** of 150.
file: `README.md`
> They are the maintainer's measurements, not a universal promise, and the reports list what was noise.
limits: four batches by the maintainer with flash-tier models; the one batch read (deepseek-v4.1-flash, 45 runs per cell) showed 0 violations in both cells, so the effect comes from the other batches.
