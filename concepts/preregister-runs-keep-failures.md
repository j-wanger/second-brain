---
name: "Record every attempt before it runs, failures included"
aliases: [run manifest first, append-only run ledger, no silent retries]
kind: process
parent: null
io: {input: a set of benchmark or experiment runs, operation: "write the manifest before admission; log skipped, timed-out and infra-failed attempts; audit winning trajectories for shortcuts", output: a result set that cannot be cherry-picked}
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: small-gaps-need-intervals, type: supports, why: a dropped failed run shifts a score more than run noise}
  - {to: append-only-memory, type: borrows_from, why: the ledger adds and never rewrites}
---
Write down every run before it starts and keep each outcome, including skips, timeouts and infrastructure failures, then audit the wins for shortcuts. A score from runs chosen afterwards cannot be trusted.

## Implementations
- notes/items/arxiv-org-abs-2608-08311.md: Ouroboros writes a run manifest before admission, keeps append-only ledgers of failed attempts, and audits trajectories
- notes/items/arxiv-org-abs-2609-09133.md: ExecCritic appendix: one declared change per challenger, metrics and budgets frozen before paired trials; no measured trial reported
- notes/items/danluu-com-agentic-testing.md: Dan Luu writes predictions before seeing results
- notes/items/arxiv-org-abs-2605-10039.md: a newer model asked a question instead of coding in 25% of trials; the study reports this as its own code-production rate instead of dropping them
- notes/items/arxiv-org-abs-2010-06595.md: Card et al.: fix the number of runs in advance; topping up runs until a variant crosses significance is invalid, and post-hoc power restates the p-value (unmeasured)
- notes/items/gh-earendil-works-pi.md: pi's evals runner plans every (case, variant, run) arm before running and alternates order by run number (unmeasured)
- +17 more like these: notes/items/harnesstax-github-io.md; notes/items/gh-facebookresearch-swe-sweep.md; notes/items/swe-agent-com-latest-usage-trajectories.md (resume silently deletes damaged records, avoid); notes/items/arxiv-org-abs-2610-38610.md (tests pre-specified in a dated analysis plan, Holm-corrected); notes/items/docs-github-com-en-actions-how-tos-manage-workflow-runs-re-run-workflows-and-job.md (newest-attempt view hides the first failure, avoid); notes/items/arxiv-org-abs-2609-17394.md (pre-register how missing verdicts count); notes/items/gh-controllablemodel-swe-skills-bench.md (newest clean report may pick a lucky rerun); notes/items/gh-harbor-framework-harbor.md (per-run lock pins inputs); notes/items/developer-microsoft-com-blog-your-ai-coding-agent-evaluation-is-only-as-good-as-.md (read full trajectories; surprising passes are hypotheses); notes/items/gh-commit-0-commit0.md (silent scope cuts hide what was never attempted, avoid); notes/items/gh-tejasvi-self-improving-agents-textbook-baselines.md (frozen pre-registrations, replay script); notes/items/arxiv-org-abs-2410-03492.md (inferred); notes/items/arxiv-org-abs-2510-11977.md (unmeasured); notes/items/parsimony-lasu-dev.md (tasks frozen before scoring); notes/items/gh-infini-ai-lab-hermit.md (invalid variants kept); notes/items/gh-meridianlabs-ai-inspect-scout.md; notes/items/gh-tianyucodings-jevharness.md (rejected proposals kept)
- notes/items/arxiv-org-abs-2610-41433.md: the analysis plan, task list and code were frozen before the first run, each deviation recorded, and an interim peek disclosed
- notes/items/arxiv-org-abs-2610-29823.md: the harness deleted failed or answerless trials and reran them up to four rounds, which hides failure rates (the case to avoid)
- notes/items/arxiv-org-abs-2607-13104.md: the survey asks self-improvement reports to state acceptance and stopping rules up front and show the whole score trajectory, seed variance and a held-out set that never fed the signal (unmeasured)
- notes/items/gh-moonriver0922-dsai6707-pace.md: PACE froze its config with 'do not retune' before 15 fixed seeds, kept 3 exploratory seeds labelled, and wrote down the NO-GO when its first idea failed a pre-registered gate
- notes/items/gh-sambowyer-bayes-evals.md: a posterior-probability decision threshold not fixed in advance invites tuning after the fact (unmeasured)
- notes/items/arxiv-org-abs-2606-24871.md: before a trial, write the keep threshold and a horizon into the plan and make inconclusive at the horizon mean no effect, so a feature must earn its place (the paper's business-horizon paradigm, applied by the note)
- notes/items/aclanthology-org-p18-1128.md: state the one-sided null hypothesis and alpha in the run ledger before each run (unmeasured)
- notes/items/swebench-com-bash-only-html.md: a run stopped by a cost or step cap shows only in its exit status, so a scorer that ignores exit status counts it as a plain failure (unmeasured)
- notes/items/arxiv-org-abs-2508-00408.md: ULT averages its mutation score only over tasks whose suite passed the baseline step, which hides failing suites; score them as zero or report the failure rate beside it (the case to avoid)
- notes/items/arxiv-org-abs-2607-10277.md: the requirement-oracle pilot excludes non-compiling oracles from its metrics, which inflates weak models; count output that does not run as a failure (the case to avoid)
- sources/repos/MSR-Orchard__execcritic.md: ExecCritic counts a run only from persisted artifacts, not a live process, keeps the full denominator, and reports gate passes, official outcomes and infrastructure errors as separate buckets (unmeasured)

- sources/repos/Homy-Xu__MemTrace.md: eval receipts record launcher, provider, container and evaluator failures as infrastructure-or-agent failure, never a model score; reruns and regrades stay distinct provenance (unmeasured)
- sources/repos/MykytaStel__repopilot.md: the next detector dataset fixes its sampling frame first, freezes development labels before tuning, labels blind with two reviewers, and runs the held-out set once (unmeasured)

- sources/repos/NousResearch__hermes-agent.md: Hermes Agent's A/B harness keeps errored runs at score 0 in the accuracy denominator and answers the agent's plain-text questions with scripted replies, after a run scored without them was discarded (unmeasured)
- sources/repos/PointFiveLabs__ai-efficiency-benchmark.md: tasks, arms, judges, metrics and decision rules are frozen before any spend, the holdout stays unread until conclusions are frozen, and no system is tuned during the campaign (unmeasured)
- sources/repos/Qijia-He__agent-budget-control.md: execution verdicts give a crashed sandbox subprocess its own infra_error label, retried or dropped rather than counted against the model (unmeasured)
- sources/repos/RealLcz__MGM.md: the README shows one evolved node at 210 / 225 on Polyglot without saying which node, model or run, how it was chosen, or any baseline (the case to avoid)
- sources/repos/THU-Agent__continual-harness-evolution.md: a harness candidate gets a score only when every declared task by attempt has one terminal artifact, so missing or cancelled trials cannot be dropped (unmeasured)
- sources/repos/akitaonrails__ai-memory.md: before a release-candidate run, write down the question, the slices that matter and the expected direction, then judge against measured run-to-run noise, not a percentage threshold
- sources/repos/alibaba__skill-up.md: the scoring denominator is fixed before the gate runs, so judge assertions skipped by a failed gate stay in the total as failed; judge tokens are counted apart from the tested agent's (unmeasured)
- sources/repos/amazon-agi__BOBA-bench.md: BOBA-bench warns that stopping attempt scheduling after the first pass biases the mean over attempts, so only pass@k stays meaningful; it runs every slot for pass@1 (unmeasured)
- sources/repos/ag2ai__whowhen_pro.md: Who&When Pro writes errored traces to results, skips them on resume and drops them from the leaderboard, so failed calls shrink the denominator (the case to avoid, read in code)
- sources/repos/code-philia__Req2Test-Bench.md: one scored generation per instance, rerun only when a provider limit or the environment interrupted it, never because of its outcome; no evaluator feedback (unmeasured)
- sources/repos/dagoSte__squadra.md: a reviewer comparison registers its manifest in advance and withholds the oracle until scoring; it asks for repeated samples and controls, and separate cohorts while permission profiles differ (unmeasured)
- sources/repos/egnaro9__evalmut.md: a holdout hash published by the suite's own author binds but does not hide, so the protocol seals a selection rule over defect reports not yet filed (unmeasured)
- sources/repos/garrytan__g-harness-evals.md: a report standard: preregister before the first trial, a cross-family judge that must agree with labelled examples, never rank rows whose ranges overlap (unmeasured)
- sources/repos/harbor-framework__harbor.md: one error-policy table maps each exception to a cause; agent timeouts, context overflow and refusals are valid measurements, sandbox and provider failures are not (unmeasured)
- sources/repos/iroiro147__dreambench-swe.md: traps are frozen before results, no trap may be authored after seeing performance, and a strong baseline passing counts as an outcome, not a defect to tune away (unmeasured)
- sources/repos/kenneth-ge__opencode-context-engineering.md: the tool-use eval retries infrastructure failures (exit code 2, API error text, exit under 5 s), but its rerun script also replaces model 'fail' rows with fresh runs and recomputes totals (the case to avoid)
- sources/repos/narumiruna__pi-extensions.md: schema-valid output can still break a required-refusal oracle, so register the allowed outputs per case before running and never add allowed results after seeing responses (unmeasured)

## History
- 2026-11-15 b3: created from Ouroboros
- 2026-11-16 s2: hub review v2 applied (signed off): hub misleading-scores
- 2026-11-16 b4: refined with ExecCritic; statement unchanged
- 2026-11-16 b4: refined with Dan Luu's agentic testing post; statement unchanged; predictions recorded in advance
- 2026-11-16 b5: refined with the factorial rule-file study; statement unchanged; a no-output outcome kept as its own rate
- 2026-11-16 b6: refined with the textbook-baselines study; statement unchanged; best-of-archive-climbs-on-noise attached
- 2026-11-16 b7: refined with With Little Power Comes Great Responsibility; statement unchanged; run count fixed in advance
- 2026-11-16 b7: refined with pi; statement unchanged
- 2026-11-16 b7: refined with the GitHub re-run docs; statement unchanged
- 2026-11-16 b7: refined with the SWE-bench convergence audit; statement unchanged
- 2026-11-16 b8: refined with SWE-Skills-Bench; statement unchanged
- 2026-11-16 b8: refined with Harbor; statement unchanged
- 2026-11-16 b9: charge-harness-errors-to-harness (technique) attached from g-harness-evals; statement unchanged
- 2026-11-16 b9: record-first-failure-before-retry (technique) attached from the Gradle test-retry plugin; statement unchanged
- 2026-11-16 b9: planned-denominator-strict-variant (technique) attached from Req2Test-Bench; statement unchanged
- 2026-11-16 b10: refined with the eval-sandbox post; surprising-pass-trigger (technique) attached; statement unchanged
- 2026-11-16 b11: refined with Repairs for Whom; statement unchanged
- 2026-11-16 b13: mixed-outcome-subset-inflates-selection (evidence+) attached; statement unchanged
- 2026-11-16 b14: refined with Commit0 (counted line); statement unchanged
- 2026-11-16 b14: textbook-baselines line folded into the count for room, content kept; statement unchanged
- 2026-11-16 b14: first-attempt-and-twin-runs (technique) attached from OpenQodex; statement unchanged
- 2026-11-16 b15: headroom-check-before-power-run (technique) attached from veriker admit-only-what-rederives; statement unchanged
- 2026-11-16 b16: refined with the benchmark-nondeterminism study (counted line); statement unchanged
- 2026-11-16 b16: refined with the Holistic Agent Leaderboard (counted line); logs-showed-shortcuts-scores-hid (evidence+) attached; statement unchanged
- 2026-11-16 f-b15: headroom-check-before-power-run moved off this idea to small-gaps-need-intervals (verifier b15); statement unchanged
- 2026-11-16 f-b15: refined with Parsimony (counted line), moved from record-harness-version (verifier b15: freezing the task population before viewing scores belongs here); statement unchanged
- 2026-11-16 f-b15: Microsoft trajectories gloss shortened for room; statement unchanged
- 2026-11-16 f-b17: hacks-in-failing-runs also attached as evidence- (verifier b17: a wins-only shortcut audit misses hacks in failed runs); statement unchanged
- 2026-11-16 f-b18: first-run-is-the-score (technique) attached from What Does a Harness Buy? (verifier b18 missed item); statement unchanged
- 2026-11-16 b21: freeze-experiment-then-seal (technique) attached from DSH harness evolution; statement unchanged
- 2026-11-16 b21: refined with Hermit (counted line); statement unchanged
- 2026-11-16 b22: refined with Inspect Scout (counted line); statement unchanged
- 2026-11-16 b22: hack-judge-names-cheats (technique) attached from METR inspect-agents; statement unchanged
- 2026-11-16 b22: first-attempt-green-rate (technique) attached from Node.js reliability reports; statement unchanged
- 2026-11-16 f-b21: SWE-sweep added to the counted line, moved from regrade-from-recorded-artifacts (verifier b21); statement unchanged
- 2026-11-16 b24: refined with JevHarness (counted line); Microsoft eval-blog gloss shortened for room, content kept; statement unchanged
- 2026-11-16 b25: refined with SWE-agent trajectories (counted line, the case to avoid; two glosses shortened for room); record-marks-own-completion and save-record-in-finally (technique) attached; statement unchanged
- 2026-11-16 m-b23: trimmed after merging parallel lanes; 16 lines counted
- 2026-11-16 b27: dedupe-and-log-rejected-proposals (technique) attached from the batched GEPA paper; statement unchanged
- 2026-11-16 b27: run-diff-flags-dropped-questions (technique) attached from evalmut; statement unchanged
- 2026-11-16 b28: drop-runs-using-known-shortcut (technique) attached; statement unchanged
- 2026-11-16 b28: model-audit-of-passing-logs (technique) attached; statement unchanged
- 2026-11-16 b30: keep-change-trajectory-with-inverses (technique) attached from the self-evolving coding agents survey; statement unchanged
- 2026-11-16 f-b24: verifier b24 (log 2987): 'read full trajectories' restored to the Microsoft eval-blog gloss, cut by the b24 trim; Dan Luu gloss reworded for room, content kept; statement unchanged
- 2026-11-16 b32: refined with HarnessTax (counted line); statement unchanged
- 2026-11-16 f-b32: Microsoft eval-blog counted-entry gloss gets back 'read full trajectories' (verifier b32, log 4202: the b32 refine cut the clause verifier b24 had restored); 2605-10039 line one word shorter, content kept; statement unchanged
- 2026-11-16 b44: disclose-post-hoc-rule-changes (technique) attached from agent-trace-integrity; statement unchanged
- 2026-11-16 f-b39: refined with Kiro, moved from no-weighted-composite-score (verifier b39, log 5461); statement unchanged
- 2026-11-16 f-b39: Kiro entry taken back out: the body is at its 250-word cap and no own line can be shortened; statement unchanged
- 2026-11-16 b52: refined with the failure-memory study; statement unchanged
- 2026-11-16 b59: refined with MemoryTax; statement unchanged
- 2026-11-16 b64: stop-reason-sensitivity-check (technique) attached from the CodeHealth token-cost study; statement unchanged
- 2026-11-16 b67: refined with the self-improving agents survey; statement unchanged
- 2026-11-17 b68: refined with PACE; statement unchanged
- 2026-11-16 b69: refined with the bayes_evals repo; statement unchanged
- 2026-11-17 b72: refined with SPRT-z; statement unchanged
- 2026-11-17 b74: lita-polyglot-best-variant-shown attached as evidence+ from Lita; statement unchanged
- 2026-11-17 b76: refined with the Hitchhiker's Guide to significance testing; statement unchanged
- 2026-11-17 b78: refined with the SWE-bench Bash Only board; statement unchanged
- 2026-11-17 b79: refined with the ULT benchmark paper; statement unchanged
- 2026-11-17 b79: refined with the business-requirements oracle pilot; statement unchanged
- 2026-11-17 b95: refined, Implementations line from the MemTrace repo study
- 2026-11-17 b97: unresolved-scored-as-penalty and rerun-only-invalid-runs (technique) attached from AsynCodeBench; statement unchanged
- 2026-11-17 b97: prereg-then-scan-variant-workspaces (technique) attached from open-agent-harness; statement unchanged
- 2026-11-17 b98: refined with the ExecCritic repo study; statement unchanged
- 2026-11-17 b99: refined with the RepoPilot repo study; statement unchanged
- 2026-11-17 b100: refined with the Hermes Agent repo study; statement unchanged
- 2026-11-17 b102: refined with the PointFive context-optimization benchmark; statement unchanged
- 2026-11-17 b102: refined with the agent-budget-control repo; statement unchanged
- 2026-11-17 b103: refined with the MGM repo study; statement unchanged
- 2026-11-17 f-b106: refined with the continual-harness-evolution completeness rule, moved from validity-gate-before-scoring (verifier b106, log 15121); signed-off statement unchanged
- 2026-11-17 b111: refined with the ai-memory repo study; statement unchanged
- 2026-11-17 b112: refined with the skill-up repo study; statement unchanged
- 2026-11-17 b113: refined with the BOBA-bench repository; statement unchanged
- 2026-11-17 f-b110: Who&When Pro line as the case to avoid, moved from planned-denominator-strict-variant (verifier b110, log 15674); statement unchanged
- 2026-11-17 b119: refined with the Req2Test-Bench repo; statement unchanged
- 2026-11-17 b121: Implementations line from the Squadra repo study; statement unchanged
- 2026-11-17 b122: refined with the evalmut repo note; statement unchanged
- 2026-11-17 b126: refined; Implementations line from the g-harness-evals repo study
- 2026-11-17 b130: refined with the Harbor repo study; statement unchanged
- 2026-11-17 b133: refined with the DreamBench-SWE repo study; statement unchanged
- 2026-11-18 b135: refined with the opencode-context-engineering repo study; statement unchanged
- 2026-11-18 b143: refined with the pi-extensions repo study; statement unchanged
