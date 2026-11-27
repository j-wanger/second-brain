# evaluation/7: governing-idea rewordings and metadata inventory (2026-11-27)
Drafts for the reviewer's review, not applied or filed. Source: sources/owner/2026-11-27-walkthrough-evaluation-7-attribution-and-cost.md (owner answer "Yes"). Signed ideas go through ./sb propose and owner acceptance at the evaluation theme closeout; unsigned ones are direct statement edits with History then. Signed records, all 50 live decision bundles and the agreement cache are unchanged now. Metadata fields are in review/evaluation-7-metadata-2026-11-27.json only (not repeated here).

## ablation-ladder (process; signed 2026-11-16T05:56:26.630Z)
- Conflict: its statement prescribes a ladder of each ingredient added separately; evaluation/7 investigates individual contributions only when that knowledge matters, credits the package otherwise, and requires no component-by-component ladder for every change.
- Current (30 words): "Score a system as a ladder: baseline, then each ingredient added separately. Part of a reported gain often comes from a better prompt or extra compute, not the feature named."
- Draft (35 words): "Where a part's contribution matters, add or remove ingredients against a fair baseline, checking interactions where justified. Part of a reported gain can come from a better prompt or extra compute, not the feature named."
- Display name: "Add or remove ingredients to see what each does, where it matters" (slug kept; current "Add one ingredient at a time to see what each does").
- Path: ./sb propose at the evaluation theme closeout; the signed record stays until owner acceptance.

## attribute-by-run-boundary (principle; signed 2026-11-17T00:19:52.779Z)
- Conflict: its statement assigns each mechanism or failure to one layer by the run boundary; evaluation/7 uses the boundary to organize evidence, not to prove cause, and allows several contributing layers or an unknown cause.
- Current (37 words): "Assign each mechanism or failure to a layer by the run boundary: inside one run is the harness; coordinating runs or holding state a later run reads is the cross-run layer. Otherwise fixes and credit land wrongly."
- Draft (34 words): "The run boundary can organize evidence: inside one run is the harness; coordinating runs or holding state a later run reads is the cross-run layer. It does not prove cause; several layers may contribute."
- Display name: "Organize mechanisms and failures by the run boundary" (slug kept; current "Assign each mechanism or failure to a layer by the run boundary").
- Path: ./sb propose at the evaluation theme closeout; the signed record stays until owner acceptance.

## compare-like-windows (principle; no direct record)
- Conflict: its statement counts a live change effective only over comparable windows and discounts a repair seen within one window; evaluation/7 allows windows, fixed cohorts, concurrent controls or other suitable designs, qualified for remaining confounds, and lets a demonstrated defect justify a narrow fix.
- Current (38 words): "Count a change to a live system as effective only when its before and after windows are comparable, such as in task mix. A repair seen within one window shows the repaired state, not that the change worked."
- Draft (33 words): "Judge a change to a live system with comparable windows, fixed cohorts, concurrent controls or another suitable design, qualifying remaining confounds. A demonstrated defect's repair can justify the fix, not a general gain."
- Display name: "A live before-and-after comparison needs comparable conditions or a qualified claim" (slug kept; current "A before-and-after comparison counts only over comparable windows").
- Path: direct statement edit with History at the evaluation theme closeout.

## cost-beside-accuracy (principle; signed 2026-11-16T20:54:23.861Z)
- Conflict: its statement requires simple baselines given the same budget; evaluation/7 shows the full relevant cost, lets equal limits help efficiency tests without requiring equal spending, and allows more spending for a worthwhile benefit.
- Current (35 words): "Report what each agent costs beside its accuracy, and compare it with simple baselines given the same budget. A higher score may come only from more calls, and cost can differ far more than accuracy."
- Draft (36 words): "Report the full relevant cost beside quality, and compare with simpler baselines where useful and feasible. Equal limits can help test efficiency; a higher score may come only from more calls, and cost can differ widely."
- Display name: "Report full relevant cost beside quality, against simpler baselines where useful" (slug kept; current "Report cost beside accuracy, against cheap baselines").
- Path: ./sb propose at the evaluation theme closeout; the signed record stays until owner acceptance.

## fork-state-per-stage (process; signed 2026-11-16T05:56:48.113Z)
- Conflict: its statement isolates every later stage on a copy; evaluation/7 isolates where independent comparisons or downstream stages need it, keeps the real sequence where mistakes, recovery or learning matter, and does not take copied files as proof of isolation.
- Current (30 words): "Snapshot the state after a stage and verify it, then run each later stage on a separate copy. A failure in one stage cannot then spoil the measurement of another."
- Draft (33 words): "Where independent comparisons or a downstream stage need isolating, run each on its own copy of a verified state, checking shared caches and services. Tests of recovery or learning keep the real sequence."
- Display name: "Isolate stages on copies of a verified state where the question needs it" (slug kept; current "Run each later stage on its own copy of a verified state").
- Path: ./sb propose at the evaluation theme closeout; the signed record stays until owner acceptance.

## judge-part-changes-by-whole-run (principle; signed 2026-11-17T12:16:20.169Z)
- Conflict: its statement requires measuring the part's share and judging any part change by the whole run's time, calls and cost; evaluation/7 keeps component benchmarks useful within scope and requires relevant whole-workflow evidence for workflow claims, with no compulsory measure trio or prior profiling.
- Current (40 words): "Judge a change to one part of an agent run, such as a tool, by the whole run's time, calls and cost, after measuring that part's share. A big gain in a small share, or one offset elsewhere, moves little."
- Draft (32 words): "A faster or cheaper part alone does not establish an overall benefit. For workflow claims, check relevant outcomes and total costs, including downstream effects; component measurements remain useful within their stated scope."
- Display name: "Judge a part's workflow benefit by the whole run" (slug kept; current "Judge a change to one part by the whole run").
- Path: ./sb propose at the evaluation theme closeout; the signed record stays until owner acceptance.

## replay-diff-regression-noise-or-drift (principle; no direct record)
- Conflict: its statement requires telling regression apart from noise and drift before counting one; evaluation/7 allows several or unresolved causes, says a noisy control does not clear a candidate by itself, and keeps a changed environment from erasing a real product failure.
- Current (35 words): "When replaying recorded agent runs to catch regressions, tell a true regression apart from run-to-run noise and from an outside fact that changed, such as an exchange rate, before counting a difference as a regression."
- Draft (35 words): "A replay difference may reflect a regression, noise, a scoring change, a changed world or several. A noisy control does not clear the candidate by itself, and drift can still reveal a real product failure."
- Display name: unchanged ("A replay difference may be a regression, noise or a changed world").
- Path: direct statement edit with History at the evaluation theme closeout.

## absent-everything-control (technique; no direct record)
- Conflict: its statement makes an arm with every context source disabled the bottom rung; evaluation/7 requires a relevant baseline without an unnecessarily broken setup, keeping required task information and protected controls.
- Current (31 words): "Make the bottom rung an arm with every context source disabled (extensions, skills, context files, templates, external tools, session) and a fixed tool list, so no element leaks into the baseline."
- Draft (32 words): "To test optional context under study, run an arm with that context disabled, such as extensions, skills, context files or templates, keeping required task information, a fixed tool list and protected controls."
- Display name: "Run a control arm with optional context off" (slug kept; current "Run a control arm with every context source off").
- Path: direct statement edit with History at the evaluation theme closeout.

## before-after-windows-must-match (technique; no direct record)
- Conflict: its statement counts a harness change effective only with comparable windows; evaluation/7 allows other suitable designs and qualified claims, and lets a demonstrated defect justify a narrow fix.
- Current (32 words): "Record each harness change with baseline, primary metric, guardrail metric, a comparison window flagged comparable, unverified or not-comparable, and a stop-or-revert condition. Count it effective only with comparable before and after windows."
- Draft (34 words): "Record each harness change with baseline, primary and guardrail metrics, the window's comparability and a stop-or-revert condition. Comparable windows or another suitable design support an effect claim; a demonstrated fix needs no matched windows."
- Display name: "Record a harness change with its comparison window and comparability" (slug kept; current "A harness change counts as effective only against a comparable window").
- Path: direct statement edit with History at the evaluation theme closeout.

## compare-only-where-event-fired (technique; no direct record)
- Conflict: its statement restricts the comparison to tasks where the event fired under every variant; evaluation/7 does not silently discard non-use, and post-treatment subsets can bias, so overall and subset results answer different questions.
- Current (35 words): "When variants differ only after an event, such as a mid-run model switch, compare them only on tasks where the event occurred under every variant, avoiding a survivor bias where easy tasks finish before it."
- Draft (36 words): "When variants differ only after an event, such as a mid-run model switch, tasks where it fired under every variant can show triggered behaviour. Account for or qualify that selection, and keep overall outcomes beside it."
- Display name: "Examine event-triggered variants where the event fired, beside overall outcomes" (slug kept; current "Compare event-triggered variants only where the event fired in all").
- Path: direct statement edit with History at the evaluation theme closeout.

## control-replay-with-unchanged-parent (technique; no direct record)
- Conflict: its statement requires a control replay before any regression call and counts a diverging pair as a pass; evaluation/7 makes such controls options where useful and says a noisy unchanged control does not automatically clear a candidate.
- Current (34 words): "Before calling a replay difference a regression, replay that task once more with the unchanged parent; if the control also diverges from the recording, count the pair as a pass on a noisy task."
- Draft (34 words): "Where a replay difference may be noise, replaying the task with the unchanged parent is one diagnostic. A diverging control marks the pair noisy or uncertain; it does not by itself clear the candidate."
- Display name: "Replay a contested pair with the unchanged parent where useful" (slug kept; current "Replay a contested pair once more with the unchanged parent").
- Path: direct statement edit with History at the evaluation theme closeout.

## cost-per-correct-result (technique; no direct record)
- Conflict: its statement makes spend per correct fix the cost report; evaluation/7 uses the measures that answer the decision without making one cost-per-success ratio compulsory.
- Current (26 words): "Report cost as total spend divided by correct fixes, not by attempts or by passes, so cheap wrong passes do not make a system look efficient."
- Draft (34 words): "Cost per correct result, total spend over correct fixes rather than attempts or passes, keeps cheap wrong passes from looking efficient. It is one useful measure, with failed work visible, not a required metric."
- Display name: unchanged ("Divide spend by verified correct results, not attempts").
- Path: direct statement edit with History at the evaluation theme closeout.

## fairness-contract-across-surfaces (technique; no direct record)
- Conflict: its statement fixes the same budgets, preamble and caps for every surface comparison; evaluation/7 keeps material conditions comparable, accounts for differences or qualifies the conclusion, and does not require equal spending.
- Current (32 words): "When comparing two tool surfaces, fix and disclose the same tasks, model, turn, token and time budgets, a checksummed corpus, one prompt preamble, one fixed tool-result cap and a deterministic tool-schema order."
- Draft (33 words): "When comparing two tool surfaces, disclose tasks, model, budgets, corpus, prompt preamble, tool-result cap and schema order. Keep material conditions comparable, account for differences or qualify the conclusion; equal limits help efficiency claims."
- Display name: "Disclose the conditions when comparing agent surfaces" (slug kept; current "Hold a fairness contract when comparing agent surfaces").
- Path: direct statement edit with History at the evaluation theme closeout.

## incident-origin-gap-fix-fields (technique; no direct record)
- Conflict: its statement says a missing gate is never the origin and requires fixed fields; evaluation/7 distinguishes location, contributors, control gaps and fix location, allows several or unknown causes, and does not force a taxonomy.
- Current (39 words): "Record incidents with separate fields: failing artefact, defect origin, environment evidence, control gap and fix layer. A missing gate is a control gap, never the origin; fix location is never evidence of origin; a rerun without change only contains."
- Draft (33 words): "Record incidents with distinct fields: failing artefact, origin, environment evidence, control gaps and fix layer, allowing several or unknown causes. A missing gate can contribute; fix location alone is not evidence of origin."
- Display name: unchanged ("Record an incident's origin, control gap and fix layer as separate fields").
- Path: direct statement edit with History at the evaluation theme closeout.

## length-matched-placebo-text (technique; no direct record)
- Conflict: its statement requires placebo and shuffled arms beside every context layer; evaluation/7 uses suitable controls when contributions matter, and equal-length filler or shuffles do not automatically isolate a mechanism.
- Current (37 words): "Beside the arm with a context layer, run a placebo arm (domain-mismatched text of equal length) and a shuffled arm (the same text, seeded shuffle), so gains from length or wording are separated from gains from content."
- Draft (30 words): "Where length or wording could explain a context layer's gain, add a placebo arm of equal-length mismatched text or a shuffled arm. These controls test specific explanations, not every mechanism."
- Display name: unchanged ("Placebo and shuffled text arms for a context layer").
- Path: direct statement edit with History at the evaluation theme closeout.

## price-build-with-break-even (technique; no direct record)
- Conflict: its statement requires a break-even count for any precomputed element; evaluation/7 includes preparation and maintenance with realistic reuse assumptions, without a mandatory break-even proof.
- Current (29 words): "Price the build of any precomputed context element, such as summaries or a memory store, together with the rollouts that use it, and state the break-even number of uses."
- Draft (35 words): "Price the build and maintenance of a precomputed context element, such as summaries or a memory store, with the uses it serves, stating reuse assumptions. A break-even count is one way, not a required proof."
- Display name: unchanged ("Price a precomputed context element's build with its uses").
- Path: direct statement edit with History at the evaluation theme closeout.

## require-the-arm-fired (technique; no direct record)
- Conflict: its statement requires the mechanism to fire in at least 2 of 3 runs; evaluation/7 checks what was used, keeps non-use as a possible product result, and sets no activation rate.
- Current (37 words): "In a two-arm comparison of one switch, with isolated data directories, seeded state and deterministic graders, require that the arm's mechanism actually fired in at least 2 of 3 runs, so a dormant arm cannot pass vacuously."
- Draft (35 words): "In a comparison of one switch, check whether the arm's mechanism actually fired, so a dormant arm is not credited with triggered behaviour. Non-use can still be a product result; no fixed activation rate applies."
- Display name: "Check whether an arm's mechanism actually fired" (slug kept; current "Count an arm only if its mechanism actually fired").
- Path: direct statement edit with History at the evaluation theme closeout.

## state-counts-only-with-a-reader (technique; no direct record)
- Conflict: its statement makes unread state a cut candidate; evaluation/7 keeps records that serve future work, human review or recovery even if no later agent has read them.
- Current (36 words): "For each state file a system writes, ask which later run reads it; state counts as a cross-run mechanism only when a later run actually reads it, and state with no reader is a cut candidate."
- Draft (35 words): "For each state file a system writes, ask which later run or person reads it. State counts as a cross-run mechanism when read; records serving human review or recovery are kept, not cut by default."
- Display name: "Ask who reads persisted state" (slug kept; current "Persisted state counts as cross-run only if a later run reads it").
- Path: direct statement edit with History at the evaluation theme closeout.

## teacher-force-each-step (technique; no direct record)
- Conflict: its statement attributes failure to each step by forcing correct actions in any multi-step evaluation; evaluation/7 fits replay to the question, and other tests need the real sequence with earlier mistakes and recovery.
- Current (36 words): "In a multi-step evaluation, execute the correct action at each step whatever the agent chose, so each step starts from correct state and a failure is attributed to that step's context, not to an earlier mistake."
- Draft (30 words): "In a multi-step evaluation, executing the correct action at each step measures each step's decisions given correct state. It does not measure whole-task success, recovery or propagation of earlier mistakes."
- Display name: "Execute the correct action each step to measure conditional decisions" (slug kept; current "Execute the correct action each step to attribute failure to that step").
- Path: direct statement edit with History at the evaluation theme closeout.

## world-drift-check-before-regression (technique; no direct record)
- Conflict: its statement fixes a search of up to four facts and a 0.75 confidence threshold for drift; evaluation/7 keeps a changed environment from erasing a real product failure and sets no such thresholds.
- Current (40 words): "Before calling a replay difference a regression, search for up to four volatile facts the recorded run relied on; count it as drift only at confidence 0.75 or above, never on a hard fail, and never when the search fails."
- Draft (35 words): "Before calling a replay difference a regression, check whether facts the recorded run relied on have changed. Drift can explain a difference without erasing a real product failure; no fixed fact count or threshold applies."
- Display name: unchanged ("Check whether a fact the recording relied on has changed").
- Path: direct statement edit with History at the evaluation theme closeout.

## reject-variant-with-unused-feature (technique; no direct record)
- Conflict: its statement rejects any variant whose feature went unused; evaluation/7 says non-use can be a legitimate product result and is not silently discarded.
- Current (30 words): "Before any significance test, check the traces: if the agent never invoked the on-request feature a variant adds, reject the variant, since an unused feature cannot have caused its gain."
- Draft (32 words): "Check traces for whether the agent invoked a variant's on-request feature. Non-invocation rules out an execution benefit, not effects of the feature's availability or instructions; keep legitimate non-use as a product result."
- Display name: "Check whether a variant's new feature was invoked" (slug kept; current "Reject a variant whose new feature the agent never invoked").
- Path: direct statement edit with History at the evaluation theme closeout.

## cheap-baselines-before-crediting-search (technique; no direct record)
- Conflict: its statement requires fresh tasks, hand fixes in every combination and removal of each edit; evaluation/7 chooses feasible baselines for the claim, reuses adequate existing comparisons, and requires no full combination experiment or component ladder for every change.
- Current (35 words): "Before crediting a search, score on fresh tasks: obvious hand fixes in every combination, one model call rewriting the seed, the seed rerun k times at matched cost, and the found agent minus each edit."
- Draft (36 words): "Before crediting a search, compare it with feasible cheap baselines chosen for the claim, such as obvious hand fixes, one rewriting call or seed reruns at matched cost, on fresh tasks where the claim needs them."
- Display name: unchanged ("Compare a search against cheap non-search baselines").
- Path: direct statement edit with History at the evaluation theme closeout.

## eval-every-chain-one-change-per-run (technique; no direct record)
- Conflict: its statement requires one architecture change per eval run; evaluation/7 credits packages unless evidence supports a more specific explanation and requires no component ladder for every change.
- Current (37 words): "Change an agent's architecture one step per eval run, require an eval task on every chain a change touches (a script fails on an uncovered chain), read the routes taken, and flag single-repetition flips as possible noise."
- Draft (32 words): "Where attributing an architecture change matters, single-change comparisons and eval tasks on the chains a change touches can help. Packages may be judged and credited together; flag single-repetition flips as possible noise."
- Display name: "Compare single architecture changes and cover touched chains where useful" (slug kept; current "Change an agent's architecture one step per eval run, with every chain covered").
- Path: direct statement edit with History at the evaluation theme closeout.

## savings-measured-only-by-holdout (technique; no direct record)
- Conflict: its statement treats only a whole-conversation holdout as measured saving; evaluation/7 keeps measured costs, estimates and assumptions distinct without mandating one design.
- Current (36 words): "Report a saving as measured only from a holdout where whole conversations stay in one arm, which also keeps the prompt cache stable; otherwise label it an estimate against a learned baseline, with a confidence interval."
- Draft (31 words): "Report a saving as measured when a suitable comparison, such as a holdout keeping whole conversations in one arm, supports it; label other figures as estimates with their basis and uncertainty."
- Display name: "Label a saving measured or estimated by the comparison behind it" (slug kept; current "Call a saving measured only when a held-out arm shows it").
- Path: direct statement edit with History at the evaluation theme closeout.

## label-unisolated-edits-confounded (technique; no direct record)
- Conflict: its statement treats any single rollout as confounded; evaluation/7 credits packages when several things changed but lets a demonstrated defect and its corrected behaviour justify a narrow fix.
- Current (37 words): "In reflection, give each changed component a verdict of helped, hurt, no observed effect or confounded, and prefer confounded when several components changed at once with no run isolating one, or one rollout is all the evidence."
- Draft (36 words): "In reflection, give each changed component a verdict of helped, hurt, no observed effect or confounded. Prefer confounded when several changed at once with no isolating evidence; a demonstrated deterministic fix can stand on one run."
- Display name: "Label an edit's effect confounded when nothing isolates it" (slug kept; current "Label an edit's effect confounded unless a run isolates it").
- Path: direct statement edit with History at the evaluation theme closeout.

## split-cost-change-price-vs-workload (technique; no direct record)
- Conflict: its statement assumes flat unit prices and assigns any remaining gap to workload; evaluation/7 keeps pricing assumptions distinct and allows several or unknown causes.
- Current (40 words): "Split a run's cost change into model or runner cost per turn or token, flat across runs of one model and effort, and workload cost, via cost per unit of work; both flat means the headline gap is workload variance."
- Draft (37 words): "Split a run's cost change into unit price, such as cost per turn or token, and workload, via cost per unit of work, checking whether unit prices stayed flat. A remaining gap may still have several causes."
- Display name: unchanged ("Split a cost change into per-turn price and workload").
- Path: direct statement edit with History at the evaluation theme closeout.

## environment-evidence-scale (technique; no direct record)
- Conflict: its statement treats a one-platform failure as showing environmental contribution; evaluation/7 keeps observed outcomes apart from uncertain causes and allows several or unknown contributors.
- Current (30 words): "Grade how strongly the environment is implicated in a failure (swap, named, baseline-only, none); a failure on only one platform shows the environment contributed, not that it caused the defect."
- Draft (32 words): "Grade how strongly the environment is implicated in a failure (swap, named, baseline-only, none). A failure on only one platform suggests the environment may contribute; it does not establish contribution or cause."
- Display name: unchanged ("Grade environment evidence as swap, named, baseline-only or none").
- Path: direct statement edit with History at the evaluation theme closeout.

## cache-hits-report-zero-tokens (technique; no direct record)
- Conflict: its statement counts a cache hit as zero tokens without distinguishing local response caches from provider prompt caching; evaluation/7 keeps actual usage, estimates and relevant cache costs distinct.
- Current (33 words): "Wrap the model in a cache keyed on a sha256 of model name, prompt and request options; a cache hit reports zero prompt and completion tokens, so cost accounting counts only real calls."
- Draft (36 words): "A local response cache keyed on model, prompt and request options skips provider calls, so its hits can record zero usage. Provider prompt caching may still be billed; keep actual usage, estimates and cache costs distinct."
- Display name: "A local response cache records zero usage on a hit" (slug kept; current "A model cache reports zero tokens on a hit").
- Path: direct statement edit with History at the evaluation theme closeout.

## Summary table
| Slug | Kind | Record | Current words | Draft words | Display name after |
|---|---|---|---|---|---|
| ablation-ladder | process | signed 2026-11-16T05:56:26.630Z | 30 | 35 | Add or remove ingredients to see what each does, where it matters |
| attribute-by-run-boundary | principle | signed 2026-11-17T00:19:52.779Z | 37 | 34 | Organize mechanisms and failures by the run boundary |
| compare-like-windows | principle | no direct record | 38 | 33 | A live before-and-after comparison needs comparable conditions or a qualified claim |
| cost-beside-accuracy | principle | signed 2026-11-16T20:54:23.861Z | 35 | 36 | Report full relevant cost beside quality, against simpler baselines where useful |
| fork-state-per-stage | process | signed 2026-11-16T05:56:48.113Z | 30 | 33 | Isolate stages on copies of a verified state where the question needs it |
| judge-part-changes-by-whole-run | principle | signed 2026-11-17T12:16:20.169Z | 40 | 32 | Judge a part's workflow benefit by the whole run |
| replay-diff-regression-noise-or-drift | principle | no direct record | 35 | 35 | unchanged |
| absent-everything-control | technique | no direct record | 31 | 32 | Run a control arm with optional context off |
| before-after-windows-must-match | technique | no direct record | 32 | 34 | Record a harness change with its comparison window and comparability |
| compare-only-where-event-fired | technique | no direct record | 35 | 36 | Examine event-triggered variants where the event fired, beside overall outcomes |
| control-replay-with-unchanged-parent | technique | no direct record | 34 | 34 | Replay a contested pair with the unchanged parent where useful |
| cost-per-correct-result | technique | no direct record | 26 | 34 | unchanged |
| fairness-contract-across-surfaces | technique | no direct record | 32 | 33 | Disclose the conditions when comparing agent surfaces |
| incident-origin-gap-fix-fields | technique | no direct record | 39 | 33 | unchanged |
| length-matched-placebo-text | technique | no direct record | 37 | 30 | unchanged |
| price-build-with-break-even | technique | no direct record | 29 | 35 | unchanged |
| require-the-arm-fired | technique | no direct record | 37 | 35 | Check whether an arm's mechanism actually fired |
| state-counts-only-with-a-reader | technique | no direct record | 36 | 35 | Ask who reads persisted state |
| teacher-force-each-step | technique | no direct record | 36 | 30 | Execute the correct action each step to measure conditional decisions |
| world-drift-check-before-regression | technique | no direct record | 40 | 35 | unchanged |
| reject-variant-with-unused-feature | technique | no direct record | 30 | 32 | Check whether a variant's new feature was invoked |
| cheap-baselines-before-crediting-search | technique | no direct record | 35 | 36 | unchanged |
| eval-every-chain-one-change-per-run | technique | no direct record | 37 | 32 | Compare single architecture changes and cover touched chains where useful |
| savings-measured-only-by-holdout | technique | no direct record | 36 | 31 | Label a saving measured or estimated by the comparison behind it |
| label-unisolated-edits-confounded | technique | no direct record | 37 | 36 | Label an edit's effect confounded when nothing isolates it |
| split-cost-change-price-vs-workload | technique | no direct record | 40 | 37 | unchanged |
| environment-evidence-scale | technique | no direct record | 30 | 32 | unchanged |
| cache-hits-report-zero-tokens | technique | no direct record | 33 | 36 | A local response cache records zero usage on a hit |

## Scope and reconciliation
- Scope: evaluation/7's bundle holds 437 items; the reviewer's preread targeted 71 (all 7 ideas including loose attribute-by-run-boundary, 36 findings and 28 techniques). This inventory read all 7 idea statements, their frontmatter, relations and every incoming relation with reason text, and the statements of all 158 techniques in the bundle; findings were not re-read for it. Eighteen preread techniques are drafted as contradicting the approved scope, their complete files read; three techniques outside the preread (reject-variant-with-unused-feature, cheap-baselines-before-crediting-search, eval-every-chain-one-change-per-run) are drafted for the same reason, their complete files also read. Source notes remain historical evidence. Every draft targets the active file (no dropped duplicate exists for these slugs).
- Direct records: ablation-ladder, attribute-by-run-boundary, cost-beside-accuracy, fork-state-per-stage and judge-part-changes-by-whole-run are signed and go through ./sb propose; compare-like-windows, replay-diff-regression-noise-or-drift and all drafted techniques are unsigned direct edits with History.
- Not drafted (compatible or conditional): among the preread techniques, branch-arms-from-frozen-draft, cost-over-every-branch, fixed-cohort-rules-out-mix-shift, interaction-contrast, judge-retry-ladder-billed-by-ledger, normalize-usage-across-providers, randomise-by-interacting-clusters, regrade-from-recorded-artifacts, same-information-reflection-arm and stop-cost-logging-before-grading are conditional methods consistent with evaluation/7. Other bundle techniques read as conditional options were not drafted.
- Metadata: ablation-ladder's and fork-state-per-stage's io.operation and io.output are aligned with the conditional methods; compare-like-windows' and attribute-by-run-boundary's outgoing reasons are revised. Incoming relations owned by other decisions are queued as reason fields only where they contradict evaluation/7, their neighbouring policy untouched: gate-writes-by-expected-lifespan (agent-memory/3), memory-must-beat-raw-history (agent-memory/1), match-compute-to-difficulty (harness-engineering/6) and stage-harness-change-live (pending improving-the-harness/7). judge-part-changes-by-whole-run's relation to cost-beside-accuracy had an unquoted comma that YAML parses into a stray key with a null value; its typed metadata uses the canonical relations field, before and after each the exact whole one-entry array, the after restoring the full reason as one quoted string; no earlier queue holds a judge-part-changes-by-whole-run field. The incoming reason edits require exact live bundle refreshes at the closeout for agent-memory/1, agent-memory/3 and harness-engineering/6 (listed below); gate-writes-by-expected-lifespan's and match-compute-to-difficulty's signed statements stay untouched, and stage-harness-change-live has no live bundle. With context-engineering/4, the cumulative refresh set is four; this follows from the metadata repairs, not a new policy approval.
- Overlap with earlier queues: no slug and field here appears in the evaluation/1 to /6 drafts or metadata, which are unchanged. One slug overlaps at a different field: evaluation/1 queues ablation-ladder's relation to separate-retrieval-from-use (after: "this one credits added ingredients"); with this draft's add-or-remove wording that reason stays accurate, adding being one of the moves, so the /1 entry is kept byte for byte. The evaluation/6 runs-section cost line was aligned in the theme only.
- Title rename: evaluation/5 and /6 each had one citation of the old evaluation/7 title, updated to the new text with a History line; their policies are unchanged.

## Bundle impacts (agreed decision records whose bundle holds a changed item)
- decision:agent-memory/1: memory-must-beat-raw-history (statement unchanged; bundle refresh queued for the evaluation theme closeout)
- decision:agent-memory/3: gate-writes-by-expected-lifespan (statement unchanged; bundle refresh queued for the evaluation theme closeout)
- decision:harness-engineering/6: match-compute-to-difficulty (statement unchanged; bundle refresh queued for the evaluation theme closeout)

## JSON (drafts)
```json
[
 {
  "slug": "ablation-ladder",
  "draft": "Where a part's contribution matters, add or remove ingredients against a fair baseline, checking interactions where justified. Part of a reported gain can come from a better prompt or extra compute, not the feature named.",
  "display_name": "Add or remove ingredients to see what each does, where it matters"
 },
 {
  "slug": "attribute-by-run-boundary",
  "draft": "The run boundary can organize evidence: inside one run is the harness; coordinating runs or holding state a later run reads is the cross-run layer. It does not prove cause; several layers may contribute.",
  "display_name": "Organize mechanisms and failures by the run boundary"
 },
 {
  "slug": "compare-like-windows",
  "draft": "Judge a change to a live system with comparable windows, fixed cohorts, concurrent controls or another suitable design, qualifying remaining confounds. A demonstrated defect's repair can justify the fix, not a general gain.",
  "display_name": "A live before-and-after comparison needs comparable conditions or a qualified claim"
 },
 {
  "slug": "cost-beside-accuracy",
  "draft": "Report the full relevant cost beside quality, and compare with simpler baselines where useful and feasible. Equal limits can help test efficiency; a higher score may come only from more calls, and cost can differ widely.",
  "display_name": "Report full relevant cost beside quality, against simpler baselines where useful"
 },
 {
  "slug": "fork-state-per-stage",
  "draft": "Where independent comparisons or a downstream stage need isolating, run each on its own copy of a verified state, checking shared caches and services. Tests of recovery or learning keep the real sequence.",
  "display_name": "Isolate stages on copies of a verified state where the question needs it"
 },
 {
  "slug": "judge-part-changes-by-whole-run",
  "draft": "A faster or cheaper part alone does not establish an overall benefit. For workflow claims, check relevant outcomes and total costs, including downstream effects; component measurements remain useful within their stated scope.",
  "display_name": "Judge a part's workflow benefit by the whole run"
 },
 {
  "slug": "replay-diff-regression-noise-or-drift",
  "draft": "A replay difference may reflect a regression, noise, a scoring change, a changed world or several. A noisy control does not clear the candidate by itself, and drift can still reveal a real product failure.",
  "display_name": null
 },
 {
  "slug": "absent-everything-control",
  "draft": "To test optional context under study, run an arm with that context disabled, such as extensions, skills, context files or templates, keeping required task information, a fixed tool list and protected controls.",
  "display_name": "Run a control arm with optional context off"
 },
 {
  "slug": "before-after-windows-must-match",
  "draft": "Record each harness change with baseline, primary and guardrail metrics, the window's comparability and a stop-or-revert condition. Comparable windows or another suitable design support an effect claim; a demonstrated fix needs no matched windows.",
  "display_name": "Record a harness change with its comparison window and comparability"
 },
 {
  "slug": "compare-only-where-event-fired",
  "draft": "When variants differ only after an event, such as a mid-run model switch, tasks where it fired under every variant can show triggered behaviour. Account for or qualify that selection, and keep overall outcomes beside it.",
  "display_name": "Examine event-triggered variants where the event fired, beside overall outcomes"
 },
 {
  "slug": "control-replay-with-unchanged-parent",
  "draft": "Where a replay difference may be noise, replaying the task with the unchanged parent is one diagnostic. A diverging control marks the pair noisy or uncertain; it does not by itself clear the candidate.",
  "display_name": "Replay a contested pair with the unchanged parent where useful"
 },
 {
  "slug": "cost-per-correct-result",
  "draft": "Cost per correct result, total spend over correct fixes rather than attempts or passes, keeps cheap wrong passes from looking efficient. It is one useful measure, with failed work visible, not a required metric.",
  "display_name": null
 },
 {
  "slug": "fairness-contract-across-surfaces",
  "draft": "When comparing two tool surfaces, disclose tasks, model, budgets, corpus, prompt preamble, tool-result cap and schema order. Keep material conditions comparable, account for differences or qualify the conclusion; equal limits help efficiency claims.",
  "display_name": "Disclose the conditions when comparing agent surfaces"
 },
 {
  "slug": "incident-origin-gap-fix-fields",
  "draft": "Record incidents with distinct fields: failing artefact, origin, environment evidence, control gaps and fix layer, allowing several or unknown causes. A missing gate can contribute; fix location alone is not evidence of origin.",
  "display_name": null
 },
 {
  "slug": "length-matched-placebo-text",
  "draft": "Where length or wording could explain a context layer's gain, add a placebo arm of equal-length mismatched text or a shuffled arm. These controls test specific explanations, not every mechanism.",
  "display_name": null
 },
 {
  "slug": "price-build-with-break-even",
  "draft": "Price the build and maintenance of a precomputed context element, such as summaries or a memory store, with the uses it serves, stating reuse assumptions. A break-even count is one way, not a required proof.",
  "display_name": null
 },
 {
  "slug": "require-the-arm-fired",
  "draft": "In a comparison of one switch, check whether the arm's mechanism actually fired, so a dormant arm is not credited with triggered behaviour. Non-use can still be a product result; no fixed activation rate applies.",
  "display_name": "Check whether an arm's mechanism actually fired"
 },
 {
  "slug": "state-counts-only-with-a-reader",
  "draft": "For each state file a system writes, ask which later run or person reads it. State counts as a cross-run mechanism when read; records serving human review or recovery are kept, not cut by default.",
  "display_name": "Ask who reads persisted state"
 },
 {
  "slug": "teacher-force-each-step",
  "draft": "In a multi-step evaluation, executing the correct action at each step measures each step's decisions given correct state. It does not measure whole-task success, recovery or propagation of earlier mistakes.",
  "display_name": "Execute the correct action each step to measure conditional decisions"
 },
 {
  "slug": "world-drift-check-before-regression",
  "draft": "Before calling a replay difference a regression, check whether facts the recorded run relied on have changed. Drift can explain a difference without erasing a real product failure; no fixed fact count or threshold applies.",
  "display_name": null
 },
 {
  "slug": "reject-variant-with-unused-feature",
  "draft": "Check traces for whether the agent invoked a variant's on-request feature. Non-invocation rules out an execution benefit, not effects of the feature's availability or instructions; keep legitimate non-use as a product result.",
  "display_name": "Check whether a variant's new feature was invoked"
 },
 {
  "slug": "cheap-baselines-before-crediting-search",
  "draft": "Before crediting a search, compare it with feasible cheap baselines chosen for the claim, such as obvious hand fixes, one rewriting call or seed reruns at matched cost, on fresh tasks where the claim needs them.",
  "display_name": null
 },
 {
  "slug": "eval-every-chain-one-change-per-run",
  "draft": "Where attributing an architecture change matters, single-change comparisons and eval tasks on the chains a change touches can help. Packages may be judged and credited together; flag single-repetition flips as possible noise.",
  "display_name": "Compare single architecture changes and cover touched chains where useful"
 },
 {
  "slug": "savings-measured-only-by-holdout",
  "draft": "Report a saving as measured when a suitable comparison, such as a holdout keeping whole conversations in one arm, supports it; label other figures as estimates with their basis and uncertainty.",
  "display_name": "Label a saving measured or estimated by the comparison behind it"
 },
 {
  "slug": "label-unisolated-edits-confounded",
  "draft": "In reflection, give each changed component a verdict of helped, hurt, no observed effect or confounded. Prefer confounded when several changed at once with no isolating evidence; a demonstrated deterministic fix can stand on one run.",
  "display_name": "Label an edit's effect confounded when nothing isolates it"
 },
 {
  "slug": "split-cost-change-price-vs-workload",
  "draft": "Split a run's cost change into unit price, such as cost per turn or token, and workload, via cost per unit of work, checking whether unit prices stayed flat. A remaining gap may still have several causes.",
  "display_name": null
 },
 {
  "slug": "environment-evidence-scale",
  "draft": "Grade how strongly the environment is implicated in a failure (swap, named, baseline-only, none). A failure on only one platform suggests the environment may contribute; it does not establish contribution or cause.",
  "display_name": null
 },
 {
  "slug": "cache-hits-report-zero-tokens",
  "draft": "A local response cache keyed on model, prompt and request options skips provider calls, so its hits can record zero usage. Provider prompt caching may still be billed; keep actual usage, estimates and cache costs distinct.",
  "display_name": "A local response cache records zero usage on a hit"
 }
]
```

## Closeout queue (reviewer-accepted 2026-11-27 at 80e198ee; review/codex-review/evaluation-7-audit-2026-11-27.md)
- Accepted as unapplied candidates: the 28 drafts above, with their display names, and the 11 typed metadata entries in review/evaluation-7-metadata-2026-11-27.json (including the canonical relations-array repair of judge-part-changes-by-whole-run).
- Signed (5; ./sb propose, owner acceptance under the standing recording authorization, export, pull at the closeout; signatures intact until then): ablation-ladder, attribute-by-run-boundary, cost-beside-accuracy, fork-state-per-stage, judge-part-changes-by-whole-run.
- Direct edits with History (23): compare-like-windows, replay-diff-regression-noise-or-drift, absent-everything-control, before-after-windows-must-match, compare-only-where-event-fired, control-replay-with-unchanged-parent, cost-per-correct-result, fairness-contract-across-surfaces, incident-origin-gap-fix-fields, length-matched-placebo-text, price-build-with-break-even, require-the-arm-fired, state-counts-only-with-a-reader, teacher-force-each-step, world-drift-check-before-regression, reject-variant-with-unused-feature, cheap-baselines-before-crediting-search, eval-every-chain-one-change-per-run, savings-measured-only-by-holdout, label-unisolated-edits-confounded, split-cost-change-price-vs-workload, environment-evidence-scale, cache-hits-report-zero-tokens.
- Bundle refreshes from evaluation/7: decision:agent-memory/1, decision:agent-memory/3 and decision:harness-engineering/6 (relation-reason edits only; the signed statements of gate-writes-by-expected-lifespan and match-compute-to-difficulty untouched). Cumulative evaluation queue: 102 drafts, 60 unique metadata fields and four bundle refreshes (with decision:context-engineering/4).
