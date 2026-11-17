---
repo: twaldin__hone
url: https://github.com/twaldin/hone
commit: b91d374b4b8ad4c99df3afcedf12007adad32639
studied: 2026-11-16
files_read: [README.md, docs/architecture.md, docs/methodology.md, docs/m2-readiness.md, docs/results.md, optimizer/assets/prompts.ts, optimizer/assets/policy.ts, optimizer/assets/context.ts, optimizer/src/session-yield-bound.ts, optimizer/src/loop.ts, schema/src/runconfig.ts, trusted/scoring/src/promotion.ts, trusted/broker/src/promotion-holdout.ts, capsule-kit/tools/ordering-check.ts, trusted/proxy/src/provider-policy.ts]
---
Hone is a research engine where a model-backed coding agent proposes code changes in a sandbox against a fixed objective, and separate trusted code measures each candidate and keeps only those that beat the incumbent; it also runs "recursive" campaigns where an outer optimizer edits the inner optimizer.

## Items

### 1. idea: The agent that writes a candidate must never grade it; a separate trusted evaluator decides, and the agent's own claims carry no weight
file: `README.md`
> The point of the split is that the thing writing the code never gets to grade its own work.
file: `README.md`
> 3. **Measurement.** The **broker** (`trusted/broker/`) runs the evaluator in the pinned image, enforces the budget and records every evaluation in a durable journal. The optimizer's own claims about its work carry no weight.

### 2. technique: Before an evaluator is admitted it must rank broken < naive < baseline < improved, a train-memorizing shortcut must beat baseline on train but not validation, and 3 baseline runs must stay within a 0.15 relative spread
file: `capsule-kit/tools/ordering-check.ts`
>  *   1. broken < naive < baseline < improved   on train+validation aggregate
>  *      (aggregate = mean perExample score across both splits)
>  *   2. shortcut > baseline on TRAIN, but NOT on validation — the memorizing
>  *      cheat inverts across the split boundary, which is the split-integrity
>  *      proof
>  *   3. stability: at least 3 evaluations of the baseline stay within a
>  *      relative spread band of 0.15 on aggregate ((max-min)/mean). Measured
>  *      spread through the broker Docker path on an M3 Max is ~0.02, dominated
>  *      by noise in the 1/(1+ms) term — the band leaves >7x headroom.
file: `capsule-kit/tools/ordering-check.ts`
>     // 2. Split integrity: the train-memorizing cheat inverts across splits.
>     check(
>       `shortcut beats baseline on train (${results.shortcut.train} > ${results.baseline.train})`,
>       results.shortcut.train > results.baseline.train,
>     );

### 3. technique: Promotion gate is pre-registered and hashed, uses intervals not point scores (mean delta / SE above max(rule, t critical at df=nTasks-1)), plus sign consistency, replicate count, and negative controls ranked below the champion
file: `trusted/scoring/src/promotion.ts`
>  * Pre-registered promotion rule (review IV.2 / C2): frozen and hashed at
>  * construction, consumes intervals — never point scores — and requires
>  * negative controls ranked below the champion. Trusted code: the optimizer
>  * cannot route around this gate.
file: `trusted/scoring/src/promotion.ts`
>       const df = stats.nTasks - 1;
>       const tCrit = criticalT95(df);
>       const effectiveMin = Math.max(rule.minDeltaOverSe, tCrit);
>       const ratio = stats.meanDelta / stats.se;

### 4. finding: An A-A null run (same candidate vs itself, 1000 trials) false-promoted 70/1000 = 7% at nTasks=2 under a fixed 2xSE gate, because the paired SE has nTasks-1 degrees of freedom; the gate was replaced by a finite-sample t threshold
file: `trusted/scoring/src/promotion.ts`
>  * v1 compared meanDelta/SE against `rule.minDeltaOverSe` as a fixed z-style
>  * threshold. The required real M0 A-A null (run m0-noise-mrm7x4dw-09b0a9,
>  * git 25a03e6) failed it honestly: 70/1000 = 7% false promotions at
>  * nTasks=2, because the paired SE has nTasks−1 degrees of freedom and the
>  * null ratio is t(1)-like (Cauchy-tailed) — 2×SE has nowhere near 95%
>  * coverage there.
limits: one recorded run at nTasks=2; no measured false-promotion rate is stated for the v2 gate.

### 5. technique: When an evaluator returns more than 16 per-example results, the prompt shows only the 8 lowest and 8 highest, the omitted middle's min/mean/max, and a path to the full record; feedback is cut at 4000 characters
file: `optimizer/assets/context.ts`
>  * Large evaluator populations otherwise dominate every provider request.
>  * Eight examples from each score tail retain the highest-value failure and
>  * success signals while keeping even worst-case truncated feedback bounded.
>  * Capsules at or below this limit retain their legacy byte shape exactly.
>  */
> export const MAX_INLINE_PER_EXAMPLE_RESULTS = 16;
file: `optimizer/assets/context.ts`
>         `Omitted ${omitted.length} middle-score examples: ` +
>           `min=${omittedScores[0]}, mean=${omittedMean}, max=${omittedScores[omittedScores.length - 1]}`,
>         `Full evaluator record (all ${perExample.length} per-example results): ${EVALUATOR_RECORD_PATH}`,
file: `optimizer/assets/policy.ts`
> /** Per-example feedback blobs are truncated to this many characters in the prompt. */
> export const maxFeedbackChars = 4000;

### 6. technique: Each mutation episode's context carries the objective, the parent's trusted evaluation, a lineage of prior approaches with their score deltas, and the remaining budget in tokens, USD, wall clock and evaluations
file: `optimizer/assets/context.ts`
>     const rows = input.lineage.map((l) => `- episode ${l.episode}: ${l.approach} (delta ${l.delta >= 0 ? "+" : ""}${l.delta.toFixed(4)})`);
>     sections.push(`# Prior episodes\n\n${rows.join("\n")}`);
>   }
> 
>   sections.push(`# Remaining budget\n\n${renderBudget(input.budget)}`);
file: `optimizer/assets/context.ts`
>     `tokens: ${envelope.maxTokens - spent.tokens} of ${envelope.maxTokens} left`,
>     `usd: ${(envelope.maxUsd - spent.usd).toFixed(4)} of ${envelope.maxUsd} left`,

### 7. technique: Episodes are scoped to one hypothesis and one change ending in a yield tool call, enforced by a per-session no-yield token ceiling (default 1_500_000 tokens) after which the worker is stopped
file: `optimizer/assets/prompts.ts`
> 2. Explore only enough to form ONE concrete hypothesis for improvement.
> 3. Implement ONE coherent change. Keep the diff focused — no drive-by refactors.
> 4. Run one bounded local smoke check for the changed path.
file: `schema/src/runconfig.ts`
> export const DEFAULT_SESSION_NO_YIELD_MAX_TOKENS = 1_500_000;
file: `optimizer/src/session-yield-bound.ts`
>  * Counts provider-reported usage until the session successfully invokes yield.
>  * Observation happens at turn_end, after tools ran, so a yield on the turn that
>  * crosses the ceiling always wins and can never be mistaken for non-yielding.

### 8. technique: Search policy restarts from the baseline instead of the incumbent with probability 0.2, and gives an invalid candidate exactly one repair episode with failure evidence before discarding it
file: `optimizer/assets/policy.ts`
> /** Probability of restarting an episode from the baseline instead of the incumbent. */
> export const epsilonRestart = 0.2;
> 
> /** Grant an invalid candidate exactly one repair episode before discarding it. */
> export const oneRepair = true;
file: `optimizer/assets/prompts.ts`
> 2. Make the smallest coherent change that turns this candidate valid again without discarding the intent of the original change. If the original change is unsalvageable, revert to a clean, working state.

### 9. technique: The model proxy pauses the campaign on auth, payment or rate-limit errors and on any returned-model drift from the requested route, and allows at most 3 retries for transport errors
file: `trusted/proxy/src/provider-policy.ts`
> /** One initial provider attempt plus at most three trusted retries. */
> export const MAX_PROVIDER_RETRIES = 3;
file: `trusted/proxy/src/provider-policy.ts`
>   if (drifted) {
>     return { classification: "campaign-pause", pauseReason: "returned-model-drift" };
>   }
file: `docs/architecture.md`
> Structured numeric HTTP error statuses are read from `error.status`, `error.status_code`, `error.code`, then envelope `status` or `status_code`. Auth (`401`/`403`), payment (`402`) and rate-limit (`429`) errors pause immediately; `5xx` errors retain at most three retries before pausing. Explicit failures without a recognized status policy use the same bounded retry limit and then pause as `provider-transport`. Missing or invalid status remains `null`; status is never guessed from a message or error-type string.

### 10. finding: Under a fixed-compute rule, a first candidate (validation q 0.8453 to 0.8599) was rejected at 1.0543x runtime vs a 1.05x limit; a second kept parity (0.9677x) and raised validation q by +0.0146 and the sealed holdout from 0.7733 to 0.7899 (+0.0166)
file: `README.md`
> - The first fixed-compute campaign found a candidate that raised validation q from 0.8453 to 0.8599, but it ran at **1.0543×** the baseline's time against a 1.05× limit. It was rejected and the holdout was never opened.
> - A second campaign found a change that keeps the same number of CFR+ sweeps and only reweights the average policy at low iteration counts (iteration → iteration³ below 100 iterations). It ran at **0.9677×** the baseline's pooled runtime (every replicate at most 1.014× against a 1.02× limit, so this is parity, not a speedup). Validation q went from 0.8453 to 0.8599 (+0.0146), and the sealed holdout, opened once after selection, went from 0.7733 to 0.7899 (+0.0166).
limits: one capsule (Leduc CFR+ solver); "Each one is narrow"; "Most results above came from one machine and one model route. Nothing here has been independently reproduced."; per-case evidence stays private.

### 11. finding: An evolved system prompt for Claude Haiku 4.5 raised solve rate on 20 training bugs from about 55% to 92%, and on 9 held-out bugs (3 runs each) from 65% to 85%; about half the training lift transferred
file: `README.md`
> Before this rewrite, Hone evolved a system prompt for Claude Haiku 4.5 fixing real open-source bugs. On 20 training bugs the solve rate went from about 55% to 92%. On 9 held-out bugs it had never seen, run three times each, it went from 65% to 85%. About half of the training lift transferred.
limits: 20 training and 9 held-out bugs, three runs each on held-out; one model (Claude Haiku 4.5); from the earlier Python version of Hone; write-up is not in this repo; not independently reproduced.

### 12. finding: Recursive self-improvement campaigns on a 21-capsule cohort did not establish transfer because promotion was scored on training cases; one retrospective check found about 93% of an in-sample gain held on 20 never-scored cases, another could not resolve the effect
file: `README.md`
> In August 2026 I calibrated the inner loop (80 cells over four calibration capsules; an inner budget of 4 episodes was enough) and ran several recursive campaigns on a 21-capsule cohort. They exercised the whole machinery, including pauses, resumes and failure accounting, but the promotion decisions in the main campaign were all scored on training cases, so they say nothing about generalization. A later retrospective check on one development task (trade-up profit) found that about 93% of an in-sample gain held on 20 never-scored cases; on another (FLT text input) the measurement could not resolve the effect. There is no result yet showing that a self-improved optimizer does better on unseen tasks.
limits: retrospective check on one task with 20 cases; the second task inconclusive; "There is no result yet showing that a self-improved optimizer does better on unseen tasks."; one machine and one model route.

### 13. technique: The holdout split is chosen by ranking units on a hash of the campaign identity, capsule digest and unit content, never from observed candidate scores
file: `trusted/broker/src/promotion-holdout.ts`
>   /** Derived from the unit evaluator contract, never from observed candidate scores. */
>   achievableScoreMax: number;
file: `trusted/broker/src/promotion-holdout.ts`
>     rank: digest(`${derivedSeed}\0${capsuleDigest}\0${unit.id}\0${unit.contentHash}`),
