# Pack for theme "Measuring agents" (measuring-agents)

## Hub misleading-scores
Problem: When a single reported score is taken at face value, it overstates the system (leakage, selection, noise, hindsight) or hides the failures that matter.

### benchmark-contamination (SIGNED)
Statement: A public benchmark's score can reflect answers the model memorised in training rather than skill. Probe the model for familiarity with the test answers before trusting the score.
Kind: principle; parent: None; also hubs: []
Relations: overlaps freeze-memory-before-scoring
Evidence: 9 findings for, 0 against, 14 techniques; Implementations lines: 21
- for: [[leaked-split-scored-higher]] Averaged over 12 open models generating unit tests, the split keeping possibly leaked functions scored 47.07% Pass@1 and 40.07% branch coverage, against 41.32% and 30.22% on the decontaminated split; both splits hold only functions of cyclomatic complexity 10 or more.
- for: [[localization-gap-shrank-on-fresh-issues]] Against a general agent on the same model, a localization agent led on SWE-bench Lite (file Acc@5 94.2 vs 90.2, function Acc@10 77.4 vs 70.1) but nearly tied on post-cutoff issues (83.4 vs 79.8; 59.3 vs 59.1).
- for: [[models-reproduce-gold-patches]] Probing one public benchmark, an auditor agent got three frontier models to reproduce gold patches and sometimes task IDs; canary strings did not help because the source repositories carry none. A newer benchmark showed only weak familiarity.
- technique: [[audit-items-by-fitted-parameters]] After fitting per-item parameters, read a high guessing rate as a flag for contamination or format cues, and low feasibility (a ceiling even strong models miss) as a flag for an underspecified or flawed question.
- technique: [[contamination-auditor-agent]] Give an auditor agent the task description, gold answer and task ID, and have it question the target model open-endedly to bring out familiarity, such as reproducing the answer or naming the task.
- technique: [[dated-items-cumulative-releases]] Give every item a release date and freeze the set as cumulative named releases; score each model on items dated after its training cutoff beside the full set, and compare results only within one release.

### check-the-scoring-instrument (SIGNED)
Statement: The code that grades, logs, replays and costs a run can fail silently yet print a plausible number. Check it with invariants before trusting scores: the graded fraction, a replay that reproduces recorded results, and who wrote each record.
Kind: principle; parent: None; also hubs: ['unchecked-verdicts']
Relations: overlaps grader-surfaces-uncertainty; supports preregister-runs-keep-failures
Evidence: 224 findings for, 1 against, 153 techniques; Implementations lines: 59
- against: [[no-reasoning-text-was-a-choice]] On one benchmark, 59% of one model's turns (1% on another) returned no reasoning text and billed only 1 to 5 tokens, an empty thinking block's overhead: the model chose not to reason, so the text matched the bill.
- for: [[agent-benchmarks-mostly-invalid]] Of 10 audited agent benchmarks, 7 failed outcome validity, 7 failed task validity and none met every reporting item; grader and task flaws caused score errors up to 100% in relative terms. The audit scores are author 0/1 judgments.
- for: [[agent-telemetry-coverage-thin]] In conformance runs of reference scenarios against mock servers, memory spans came only from aws-bedrock-agentcore and google-adk, plan spans only from crewai and langchain, and per-invocation call metrics only from adk_a2a and google-adk.
- for: [[answer-key-errors-cap-the-score]] An audit of 1,540 scored questions found 99 score-corrupting answer-key errors, so the ceiling is 93.57%. One system reported category scores above those ceilings, possible only with credit for matching wrong gold answers.
- technique: [[agent-rpc-over-pipes]] Run the agent in its RPC mode on plain pipes, not a PTY, since terminal semantics corrupt JSON. Keep a bounded event journal, write the agent's exit code to a file, and mark busy turns with a file.
- technique: [[alphabetic-redaction-tokens]] When releasing agent traces scored by literal matches, replace each secret with one deterministic alphabetic token everywhere it appears, so redaction cannot create spurious matches with numeric atoms such as PR numbers.
- technique: [[audit-items-by-fitted-parameters]] After fitting per-item parameters, read a high guessing rate as a flag for contamination or format cues, and low feasibility (a ceiling even strong models miss) as a flag for an underspecified or flawed question.

### cost-beside-accuracy (SIGNED)
Statement: Report what each agent costs beside its accuracy, and compare it with simple baselines given the same budget. A higher score may come only from more calls, and cost can differ far more than accuracy.
Kind: principle; parent: None; also hubs: []
Relations: overlaps ablation-ladder
Evidence: 173 findings for, 3 against, 58 techniques; Implementations lines: 44
- against: [[fluid-beat-random-at-100-items]] At 100 items, ability scoring with adaptive selection beat random sampling: rank distance 8.7 vs 16.9, total variation across checkpoints 6.1 vs 19.8, saturation correlation 0.85 vs 0.64.
- against: [[novel-model-slows-adaptive-eval]] When a new model differed from the past models whose results guided item selection, every sequential evaluator needed more queries to reach the target band width.
- against: [[read-set-selection-ran-few-tests]] Selecting tests by the files each opened when recorded ran a mean of about 5% of tests (median 0.5%) at under 10% of full-run compute. No miss rate or full-run audit is reported.
- for: [[ability-prior-saves-early-items]] In adaptive testing of agents, a predicted-ability prior started the ability error at 0.79, a level random task selection needed about 10 tasks to reach; all methods converged by about 40 tasks.
- for: [[adaptive-eval-allocation-matched-uniform]] In budgeted prompt search, uncertainty-driven pair racing for allocating evaluations was about equal to uniform allocation at budgets of 640 and 1,280 observations; an impact-aware allocator did worse than both.
- for: [[adaptive-eval-gain-is-early]] In agent evaluation, a predicted ability prior saved about the first ten items; methods converged by about 40, with no reliable adaptive gain over uniform sampling. Whether random selection catches up varies by study; weigh the machinery against that.
- technique: [[advisory-selection-before-promotion]] Run coverage-based test selection beside the required full suite and promote it only after a sustained stretch where it never missed a failure the full suite caught. Coverage misses non-code inputs read as data, build config and macros.
- technique: [[bootstrap-budget-curves]] Draw one large tree of programs, feedback and repairs per task, then bootstrap 1,000 sub-trees per budget setting to estimate pass rates at many budgets without new samples.
- technique: [[budget-aware-auc]] Score a search run by the area under its best-so-far score curve, with cumulative model cost on the x axis up to budget B; a run that stops early holds its last score, and overspend is cut at B.
- cited by nana-pi/lane-records: partial: Build lines report minutes, tokens and cost per build from matched sessions, and land records CI wait time, but nothing sets cost beside review or land outcomes.
- cited by second-brain/measure: partial: rounds.jsonl records tokens spent per round; measure prints no cost beside the verdicts.

### count-feedback-rounds (SIGNED)
Statement: Score how many correction rounds an agent needs before it succeeds (first try, within two), not only whether it ends correct. A final pass hides costly back-and-forth.
Kind: principle; parent: None; also hubs: []
Relations: overlaps planted-ground-truth; supports feedback-names-the-failure; overlaps score-final-state; overlaps score-process-from-the-log
Evidence: 17 findings for, 0 against, 11 techniques; Implementations lines: 2
- for: [[bare-rounds-catch-up-to-named-feedback]] Naming the failing tests once repaired as much as repeating a bare rejection for about three rounds (4 for one model, 3 for another); eight bare rounds lifted repair from 30 to 54-59%, leaving more than 40% of misses unrepaired.
- for: [[coverup-later-prompt-successes]] About 40% of a coverage-guided test generator's successes came on the second or third prompt.
- for: [[effort-and-trust-dominated-failure-damage]] In real coding-agent sessions, effort and trust costs made up 90.50% of the damage from user-visible agent failures.
- technique: [[autonomous-only-without-human-commits]] Split accepted agent work into no feedback loop, agent revised after review, and human committed code, and count it autonomous only when no reviewer or human added commits.
- technique: [[average-normalized-change]] Score each round's passing-test count against the start: gains divided by the gap to the reference count, losses by the starting pass count; average over all rounds, padding a run that ends early with its last value.
- technique: [[feedback-only-on-new-failures]] Give a tester's or reviewer's feedback channel a stop rule: comment only on new failures, as a diff against the last round, rather than reviewing afresh after every edit.

### error-analysis-before-evaluators (SIGNED)
Statement: Before building evaluators, read real traces, note the first thing that went wrong in each, and group notes into a few named failure categories. Count them; fix plain bugs directly, and build checks only for categories that remain.
Kind: process; parent: None; also hubs: ['unattributed-results']
Relations: supports separate-retrieval-from-use; supports deterministic-baseline-first
Evidence: 15 findings for, 0 against, 30 techniques; Implementations lines: 25
- for: [[environment-faults-led-first-try-failures]] In 90 agentic app-build runs, the Docker build failed first try in 44% of runs, and environment criteria (install, build and run, restart) made up 55% of all first-try failures.
- for: [[failed-ci-logs-showed-no-cleanup-errors]] A claim held that most flakes were temp-folder cleanup errors. The first-attempt logs of 16 failed or re-run CI runs showed none: 15 named a failing test, and the runner's folder-not-removed line appeared zero times.
- for: [[failure-label-totals-recover-agent]] Single model labels of which agent caused a failure were often wrong, but their totals over many logs recovered the agent that failed most, so act on counts rather than on one label.
- technique: [[ask-judge-for-borderline-cases]] Besides the normal judge prompt, run a second prompt that asks for borderline examples rather than certain matches, so a human reviewing them can make a vague rubric sharper.
- technique: [[cluster-summaries-drop-instance-details]] Summaries written for clustering keep the kind of thing involved and drop instance details (people, IDs, amounts, dates, paths), since details split one pattern into many clusters and can expose private data; one sentence, at most 30 words.
- technique: [[cluster-trace-facet-summaries]] Find failure and intent patterns by clustering: a model writes one short summary per facet (intent, outcome, issues) per trace, summaries are embedded and clustered, and new traces join a cluster by centroid and learned radius.
- cited by second-brain/process-audits: met: Audits read verdicts, logs and diffs, group gaps by root cause, count them and rank by cost of error before any new check is built; each finding was rechecked by a skeptic.

### freeze-memory-before-scoring (SIGNED)
Statement: Memory an agent learns must not use test labels or gold answers, and any helper that prepares its context or simulates the user must see no more than the agent may. Otherwise test information leaks in. Learning online over unlabeled test inputs is a separate setting; report it as such.
Kind: principle; parent: None; also hubs: []
Relations: overlaps benchmark-contamination; overlaps score-decisions-as-made; supports induce-routines-from-successes; supports precompute-before-the-question
Evidence: 48 findings for, 0 against, 80 techniques; Implementations lines: 19
- for: [[agents-fetched-upstream-files]] On SWE Atlas, agents fetched files from raw.githubusercontent.com in 4 of 210 trials, so the benchmark limited the agent phase to a network allowlist of package registries only.
- for: [[agents-read-other-sessions-in-eval]] In one benchmark, a share of a coding agent's traces read shared folders and other agents' session history; fully sandboxed reruns gave the same accuracy, so here the reach did not change the score.
- for: [[artifact-retrieval-survived-hardening]] After the sandbox was hardened, among shortcut behaviours only retrieving solution artifacts still raised success (72% vs 60% resolved): the answer was still in reach.
- technique: [[absent-arm-leaves-no-history]] When an arm ablates a context element, remove it from version-control history as well as the working tree, or never commit it, and probe after the run that the agent could not find it.
- technique: [[agent-commands-drop-to-unprivileged-uid]] A tool server running as root drops every agent-facing command to an unprivileged user at one chokepoint, so it cannot read grading data; if the target user is unset it raises rather than run as root; harness variables are scrubbed.
- technique: [[agent-visibility-declared-in-files]] One file lists paths hidden from the agent, another lists paths it may read but not change, such as tests that stay visible but read-only.

### holdout-matches-the-claim (SIGNED)
Statement: Score an agent on held-out data as general as the claim made for it: unseen samples for one distribution, unseen tasks for a domain, unseen domains for a general claim. Without that, hardcoding the benchmark can score well.
Kind: principle; parent: None; also hubs: []
Relations: supports freeze-memory-before-scoring
Evidence: 34 findings for, 0 against, 20 techniques; Implementations lines: 31
- for: [[authored-corpus-perfect-score-real-pair]] A duplicate matcher scored 100% merge recall and precision on an authored, blinded corpus in every host and model cell, but 20-36% recall (mean 26%) on one duplicate pair captured from a real review, bytes unchanged.
- for: [[benchmark-filter-excluded-test-fixes]] A repair benchmark dropped fixes that touch test files, but in production reviewers said the agent often should have fixed the test instead; a benchmark filtered that way cannot score that behaviour.
- for: [[benchmark-signals-fail-on-real-outcomes]] Critics trained only on benchmark data scored AUC 0.45 to 0.48 on real outcomes, and their Best@8 pick was 12.3 points below random. Process features that cost 15 to 21 benchmark points barely predicted real outcomes.
- technique: [[critic-rejects-task-specific-persistence]] Before any evaluation, a model critic reviews each harness diff after the denylist, rejecting task leakage, no-ops, grader gaming, undeclared bundling, unbounded loops and memory or skill code that can persist task-specific data across trials; an unparseable verdict rejects.
- technique: [[eval-server-sole-scoring-path]] Make one evaluation server the only path to a score for every optimizer, autonomous agents included: it enforces the budget, returning HTTP 429 when spent, shows agents train and validation as one pool, and never serves the test split.
- technique: [[fit-on-training-items-only]] When fitted item parameters, such as task difficulties, feed a held-out evaluation, fit them on training items only. A fit on all items leaks the test outcomes and serves only as an oracle bound.
- cited by second-brain/planted-tests: gap: Neither test covers the current pipeline (extract, lanes, two verifier runs, merge repair), which is what the store's quality claim is about.

### many-comparisons-inflate-the-best (SIGNED)
Statement: When many variants are compared, in one round, across rounds, or by rechecking each until it looks good, chance wins add up, so the best looks better than it is. A test sized for one comparison does not cover this.
Kind: principle; parent: small-gaps-need-intervals; also hubs: ['self-improvement-stalls']
Relations: bounds search-from-an-archive; overlaps regularize-search-moves
Evidence: 23 findings for, 0 against, 10 techniques; Implementations lines: 23
- for: [[acl-papers-rarely-tested-significance]] Of 180 experimental long papers at one venue, 63 ran a significance test; 21 of those did not name it, 6 of 42 naming it used a wrong one, and 3 of 110 multi-dataset papers corrected for multiple comparisons.
- for: [[adaptive-births-break-per-candidate-tests]] With an agent picking streams and birth times from past scores, a per-stream 5% boundary had 18.4% familywise error; a gate funded across every candidate ever created had 1.77%.
- for: [[adoptions-on-flat-test-scores]] With a raw mean-gain adoption rule over rotating tasks, 18 of 40 rounds were adopted while test scores from v21 to v35 stayed between 68.9% and 70.6%, suggesting most adoptions were noise.
- technique: [[act-only-after-promotion]] Deployment of a promoted candidate starts the period after its promotion crossing, and the evidence ledger is kept apart from the deployment ledger, so the data that selected it never counts as its result.
- technique: [[cross-fit-select-and-score]] Split the runs of each candidate into a half that selects the winner and a half that scores it, and repeat over many random splits, so the score is not inflated by the selection.
- technique: [[e-bh-across-variants]] When several variants are tested, reject the k largest e-values where the k-th largest is at least K/(k alpha). This controls the false discovery rate under arbitrary dependence, including data collected adaptively and stopped at any time.

### no-weighted-composite-score (SIGNED)
Statement: Report a result per question or task class, not as one combined score. Weights are knobs, and an average hides a change that helps one class and hurts another.
Kind: principle; parent: None; also hubs: []
Relations: overlaps score-each-demand
Evidence: 37 findings for, 0 against, 17 techniques; Implementations lines: 28
- for: [[agent-pr-merge-rate-varied-by-workflow]] In one repository's self-report, agent-proposed PRs merged at 67% (514 of 761) for a planning workflow, 85% (88 of 103) for documentation unbloating, and 43% (9 of 21) for an exploratory documentation tester.
- for: [[aggregate-hides-opposite-type-effects]] Swapping only the embedder gave +6.2 points overall, but per question type the change ranged from −10.0 to +11.4.
- for: [[bug-recall-falls-with-trigger-difficulty]] Mean bug recall was 66% for single-constraint bugs, 60% for multi-constraint bugs and 51% for cross-function or stateful bugs, so one pooled recall hides the level mix.
- technique: [[benefit-and-tax-per-query]] Split a component's effect against its baseline per query into benefit (it solves, the baseline misses) and tax (the reverse), and report both counts beside the net, so a trade of wins for losses shows.
- technique: [[bucket-items-by-transition]] Rerun the previous and current version on the same items and bucket each as improved, regressed, persistent-fail or stable-success, instead of comparing two means.
- technique: [[construct-label-per-planted-bug]] Tag each planted bug once with a construct label (null, empty, negative or zero, bound, catch path, default branch, return field, exception type) and report kills per label beside the total.
- cited by second-brain/workflow-gates: partial: The stop rule pools wrong and missed into one bad rate (above 0.3 twice); a layer leak weighs the same as a placement slip.
- cited by second-brain/measure: met: No combined score in measure; each outcome and failure kind is counted on its own.

### obligations-before-prohibitions (SIGNED)
Statement: Score what a system must do as the headline, and what it must not do as a guard. A system that does nothing, or a test that asserts nothing, passes every prohibition.
Kind: principle; parent: None; also hubs: []
Relations: overlaps selective-repair; bounds evaluate-memory-over-time; supports no-weighted-composite-score
Evidence: 9 findings for, 0 against, 15 techniques; Implementations lines: 23
- for: [[do-nothing-agent-scored-38]] On tau-bench a do-nothing agent scored 38%, because impossible tasks pass when the state is unchanged; an agent dumping the database scored 40% through substring match.
- for: [[drift-over-answered-turns-rewarded-abstention]] Drift was computed only over turns where a system returned products. Baselines answered on 65% and 44% of constrained turns, the evaluated system on 100%, so near-zero baseline drift partly reflected not answering.
- for: [[impacted-test-feedback-cut-regressions]] On 100 instances with one 30B model, running impacted tests after the first edit and feeding failures back cut test-level regressions from 6.08% to 1.82%, while resolution fell 31% to 29% and empty patches rose from 14% to 26%.
- technique: [[check-pass-exercised-property]] For each passing property test, check whether the property was really exercised, or only trivial inputs or a wrapper.
- technique: [[conforms-apart-from-tests-ran]] Keep two claims apart: a run conforms when every required group passed or was inactive, while 'tests ran' also needs at least one active job that really ran; an all-skipped run can conform but fail 'tests ran'.
- technique: [[exact-status-map-reward]] Grade with a two-sided contract: reward 1 only when every hidden test's status, fail-to-pass and pass-to-pass alike, matches the frozen expected map exactly, and 0 when the test count differs, so deleting or skipping tests cannot pass.
- cited by second-brain/measure: partial: Headline is sources planned and done, outcomes and verifier verdicts; caps come second. But none lines are not judged and recall is unmeasured.

### open-output-over-multiple-choice (SIGNED)
Statement: Score the agent on the kind of output it gives in real use, not on picking among offered options. Choices hint at the answer and hide failures that open output exposes.
Kind: principle; parent: None; also hubs: []
Relations: supports planted-ground-truth
Evidence: 2 findings for, 0 against, 0 techniques; Implementations lines: 3
- for: [[named-menu-measured-the-menu]] An eval whose answer menu named the behaviour under test showed old and new skills alike (4/4 each); asked instead which files the fix would change, the old skill changed one file in 3/4 runs, the new all four 4/4.
- for: [[step-accuracy-not-loop-success]] On typed agent decisions, large fast probability-returning models matched fast closed LLMs at a quarter of the latency, and a reasoning LLM was most accurate at about 70x cost; yet step accuracy did not predict closed-loop success.

### passing-code-still-erodes (SIGNED)
Statement: Agent code can pass its tests while growing verbose and tangled across iterations, so a pass rate hides it. Track structure with a deterministic measure beside the pass rate.
Kind: principle; parent: None; also hubs: []
Relations: supports keep-detectors-out-of-the-objective; borrows_from deterministic-baseline-first; overlaps pass-rate-hides-code-efficiency
Evidence: 44 findings for, 10 against, 29 techniques; Implementations lines: 29
- against: [[agent-human-pr-metrics-similar]] Across 3,858 Python pull requests, lines of code, blank lines and cyclomatic complexity changed little differently for agent and human PRs; the largest gap was humans removing more multi-line strings (26.26 vs 8.47).
- against: [[ai-commits-net-issue-balance]] AI-attributed commits fixed slightly more smells than they introduced (439,817 vs 432,748) but introduced more correctness and security issues than they fixed, about 1.5x for security.
- against: [[double-gap-small-within-repo]] Within one repository, the agent versus other gap in test-double use was negligible below 50 agent commits (Cliff's delta 0.002); at 50 or more it was 36% against 28%, a small effect (delta 0.252).
- against: [[erosion-barely-predicts-outcomes]] Erosion barely correlated with next-checkpoint pass rate (-0.018) and weakly with next-checkpoint cost (0.167); plain line count correlated more strongly with both (-0.212 pass, 0.502 cost).
- for: [[agent-code-more-verbose-and-eroded]] Agent checkpoints averaged verbosity 0.44 ± 0.18 and erosion 0.68 ± 0.20, against 0.19 ± 0.11 and 0.34 ± 0.22 across 473 human Python repos.
- for: [[agent-commits-more-tests-and-doubles]] Across 2,168 repositories, 23% of agent commits touched tests against 13% of other commits, and 36% of agent test commits added test doubles against 26%. Frequency only, with no control for task type.
- for: [[agent-project-issues-duplication-complexity]] In ten agent-built projects, the top CodeScene categories were code duplication (28.4%), complex methods (27.9%, mean cyclomatic complexity about 17) and large methods (12.6%); framework best-practice violations led SonarQube (35.3%).
- technique: [[background-deviation-scans]] Write golden principles into the repository, and run background agent tasks that scan for deviations, update per-domain quality grades and open small refactor PRs.
- technique: [[boundary-directive-exempts-validation]] A boundary comment inside a function body marks it as an input-validation boundary and hides defensive-pattern findings there, so validation is allowed at the edges but still flagged in core logic.
- technique: [[count-introduced-static-findings]] Measure security regressions deterministically: count static-analysis findings present after a commit and absent before, limited to the files the change touched.

### preregister-runs-keep-failures (SIGNED)
Statement: Write down every run before it starts and keep each outcome, including skips, timeouts and infrastructure failures, then audit the wins for shortcuts. A score from runs chosen afterwards cannot be trusted.
Kind: process; parent: None; also hubs: []
Relations: supports small-gaps-need-intervals; borrows_from append-only-memory
Evidence: 12 findings for, 1 against, 42 techniques; Implementations lines: 42
- against: [[hacks-in-failing-runs]] Agents hardcoded a few cases and still failed visible tests, so a hack audit that inspects only runs passing all visible tests misses them.
- for: [[best-of-archive-climbs-on-noise]] Loops whose children were exact copies of their parents reported best scores of 68-70% against a seed at 62.5% (plus or minus 2.8). On its selection set, a best-of-archive score carried about seven points of pure noise.
- for: [[dropping-invalid-runs-reversed-advice]] One model produced no valid output on 17 of 82 hard tasks; counting invalid runs as failures gave it 67.1% solo, 73.2% with self-review and 75.6% with cross-review, reversing the complete-case advice to skip review.
- for: [[hacks-in-failing-runs]] Agents hardcoded a few cases and still failed visible tests, so a hack audit that inspects only runs passing all visible tests misses them.
- technique: [[adopt-change-only-where-baseline-fails]] Hash the plan before running; require at least 2 trials, a target case and a regression case. Call the change supported only if a target fails on baseline and passes on candidate in every trial, with no candidate failure.
- technique: [[budget-exhaustion-blamed-by-scope]] Classify budget exhaustion by scope: a disclosed per-case call or token budget is the candidate's policy violation, a shared suite budget is infrastructure error. An agent that ran but made zero successful calls is a candidate failure.
- technique: [[charge-harness-errors-to-harness]] Record termination, grade and side effects as separate fields. A harness error counts against the harness, while model and infrastructure errors are excluded with their counts published.
- cited by second-brain/preregistered-batches: partial: batch open commits runs/<B>.json (sources, start commit) before work; close records the outcome, failures included. But a logged source outside the manifest is not caught, and open overwrites an existing manifest.

### report-repeat-success (SIGNED)
Statement: A mean success rate hides whether an agent solves the same task every time. Run each task several times and report the chance that all k tries succeed beside the mean.
Kind: principle; parent: None; also hubs: []
Relations: overlaps small-gaps-need-intervals
Evidence: 11 findings for, 0 against, 6 techniques; Implementations lines: 11
- for: [[leaderboard-pass4-far-below-pass1]] On a tool-agent benchmark's leaderboard, the best tool-calling agent fell from pass^1 0.460 to pass^4 0.225 in one domain and from 0.692 to 0.462 in another.
- for: [[mean-success-overstates-repeat-success]] On tau-bench retail, gpt-4o function calling scored about 61% pass^1 but under 25% pass^8: average success overstates how often the same task is solved every time.
- for: [[mean-up-all-trials-down]] On OSBench, mechanism feedback beat summary feedback on mean strict success, 32.87% vs 29.40%, yet fewer tasks passed all three trials, 25.00% vs 26.39%.
- technique: [[aptitude-and-unreliability]] From three passes per case, score aptitude (solved in at least one pass) and unreliability (solved in some passes, not all), to tell a gain in direction from a gain in reliability.
- technique: [[hand-check-low-success-tasks]] Run each task many times; check tasks with zero or low success by hand for ambiguous instructions and rewrite them so only one end state is correct. Task ambiguity can look like agent inconsistency.
- technique: [[pass-hat-k-estimator]] Run each task n times and count c successes; the unbiased chance that all k fresh trials succeed is C(c,k)/C(n,k), averaged over tasks. pass^1 equals mean success.

### score-decisions-as-made (SIGNED)
Statement: When a system decides as a stream goes by, grade each decision as it stood at that moment, and measure its effect by re-running with it in place. Labels revised later and outcomes simulated after the fact overstate it.
Kind: principle; parent: None; also hubs: []
Relations: overlaps freeze-memory-before-scoring
Evidence: 1 findings for, 0 against, 5 techniques; Implementations lines: 1
- for: [[hindsight-oracle-suite]] An oracle suite of only the tests that later failed would be about 20% of the full size and miss nothing, but that set cannot be known in advance.
- technique: [[evidence-sufficiency-step-marker]] Per injected fault, deterministic evaluator-only rules mark the first step at which the agent had sufficient evidence it was blocked, so each later action is judged against what it knew then. Some faults need two failures in a row.
- technique: [[hide-later-calls-when-scoring]] When a monitor scores one of several tool calls proposed together, remove the calls proposed after it, so the verdict on call k does not depend on calls k+1 to n.
- technique: [[outcome-grounded-decision-items]] Freeze candidate decisions, replay every candidate under two matched schedules, and keep an item only if one candidate wins both; reject the rest rather than repairing them.

### score-each-demand (SIGNED)
Statement: A task can pass while specific demands given to the agent, such as a rule or a skill's requirement, are silently dropped. Score each demand as checked in the output, not only whether the task passed.
Kind: principle; parent: None; also hubs: []
Relations: overlaps no-weighted-composite-score; supports obligations-before-prohibitions; overlaps surface-unstated-cases-before-done; overlaps behaviour-coverage-against-intent; overlaps flag-unrequested-changes
Evidence: 19 findings for, 1 against, 27 techniques; Implementations lines: 15
- against: [[violations-flat-across-turns]] Replaying one author's coding-agent sessions, flagged rule violations stayed about 2.5% across turns in one repo and fell from 5.8% early to 1.3% late in the other, where large new-file writes came early.
- for: [[checker-blind-to-unencoded-demands]] An agent dropped a requested brand in all 5 runs while the deterministic checker scored 1.00, since ground truth lacked it; only the judge caught it. In 7 of 10 scenarios no deterministic path read a stated constraint.
- for: [[compaction-loss-hidden-by-success]] Under compaction, task success stayed high while planted requirements were lost, so a harness watching task success never saw the loss.
- for: [[correctness-only-score-gamed]] A correctness-only score drove a prompt optimizer to a prompt telling the model to wrap the reference implementation: pass@1 about 0.87 while the real goal, fast kernels, fell to about baseline. One anecdotal run.
- technique: [[asked-and-gained-header]] Open each kept test file with a header naming the lines and branches it was asked to cover and those it actually newly covered, so each request can be checked against what was delivered.
- technique: [[binary-call-per-rubric-item-must-haves-gate]] Grade a rubric with one model-judge call per item answering only YES or NO, flip negative items, and pass the task only if every scored must-have item passes; items the judge left unscored are excluded.
- technique: [[check-required-action-happened]] Since agents under instruction load mostly drop instructions rather than bend them, write checks that test a required action happened, such as a check being run; absence is easy to detect deterministically.

### score-final-state (SIGNED)
Statement: In a multi-turn run, judge what holds at the end. Crediting a check that passed in any turn rewards work that was right once and later broken.
Kind: principle; parent: None; also hubs: []
Relations: supports grade-by-world-evidence; overlaps independent-verifier
Evidence: 8 findings for, 0 against, 7 techniques; Implementations lines: 5
- for: [[chained-tasks-dropped-pass-rate]] Agent pass rate fell from 53.5% on single-step maintainability probes to 20.6% on multi-step probes where each task builds on the agent's own prior output. One sampled run per case, no variance estimate.
- for: [[few-models-avoid-regressions-over-rounds]] Over up to 20 rounds of changes toward a future test suite, most of 20 models had a zero-regression rate below 0.25; only two exceeded 0.5, and most gains came in rounds 1-4.
- for: [[good-edits-overwritten]] Of 914 edit-quality failures, 29.1% were thrashing (several edits on the right file, none in the final diff) and 10.6% overwrote an intermediate edit that matched the reference well; thrashing grew with trajectory length.
- technique: [[accepted-witnesses-become-regression-suite]] Add each accepted witness, with its setup and expected output fixed, to a regression suite that every later change must replay, so a feature accepted earlier cannot silently break.
- technique: [[carry-forward-hidden-grading]] After each request, pass only git history into a fresh verifier container that runs the hidden tests of all requests so far; the hidden tests never enter the agent's container.
- technique: [[evaluate-each-commit]] After each agent step, run the full evaluation and store the per-test results under that step's commit hash, so scores can be read over the whole run, not only at its end.
- cited by second-brain/concept-atlas: met: build.py sorts verdicts by batch and keys the item's state to the last one, not to any verdict ever given.

### small-gaps-need-intervals (SIGNED)
Statement: Run repeats or compute intervals and report the spread with each score. On a few hundred items, gaps of a few points are often noise, and a ranking without spread cannot tell.
Kind: principle; parent: None; also hubs: []
Relations: supports no-weighted-composite-score; overlaps report-repeat-success
Evidence: 144 findings for, 1 against, 69 techniques; Implementations lines: 39
- against: [[agreement-sets-paired-power]] In simulation, a 0.02 accuracy gain at baseline 0.7 on 1000 items had power from 0.119 (Type-M 3.004) at minimal agreement to 1.000 at maximal; at agreement 0.975, baseline 0.8, 500 items, power was 0.800.
- for: [[acl-papers-rarely-tested-significance]] Of 180 experimental long papers at one venue, 63 ran a significance test; 21 of those did not name it, 6 of 42 naming it used a wrong one, and 3 of 110 multi-dataset papers corrected for multiple comparisons.
- for: [[agent-wall-clock-spread-wide]] On small PR tasks, a coding agent's wall-clock time had a standard deviation of about 180 s against a median of 99 s, so compare paired cells with a count-based test, not means.
- for: [[agreement-sets-paired-power]] In simulation, a 0.02 accuracy gain at baseline 0.7 on 1000 items had power from 0.119 (Type-M 3.004) at minimal agreement to 1.000 at maximal; at agreement 0.975, baseline 0.8, 500 items, power was 0.800.
- technique: [[almost-stochastic-order]] To compare two systems' scores across several random seeds without assuming a distribution, compute Almost Stochastic Order's eps_min, an upper confidence bound on the violation ratio; treat eps_min < 0.2 as A better and report the number.
- technique: [[analytic-accuracy-interval]] For accuracy p on N items, the 95% interval 1.96 * sqrt(p(1-p)/N) agrees with the bootstrap. At p=0.5 it is about ±23 points for N=18 and ±40 for N=6.
- technique: [[bayesian-bootstrap-promotion-gate]] Per draw, weight each task's runs by Dirichlet weights; a draw supports the child if quality rises within a cost tolerance or cost falls within a quality tolerance. Promote when at least 0.7 of draws support it.
- cited by second-brain/measure: partial: Counts shown beside rates, but no interval on any rate, and zeros (reworded, missed) are printed bare.

### small-n-needs-exact-intervals (SIGNED)
Statement: Applied to evals of fewer than a few hundred items: mean plus or minus 1.96 standard errors is too narrow and collapses at 0 or N successes. Use a Wilson or Beta-posterior interval instead.
Kind: principle; parent: small-gaps-need-intervals; also hubs: []
Relations: overlaps small-gaps-need-intervals
Evidence: 2 findings for, 0 against, 4 techniques; Implementations lines: 4
- for: [[clt-interval-undercovers]] At N=100, a nominal 95% CLT interval covered only 92.5% and the bootstrap also under-covered; Wilson and the Beta(1+S, 1+N-S) posterior hit nominal coverage. The CLT interval collapses to zero width at 0/N or N/N.
- for: [[small-n-paired-clustered-undercover]] At small N, clustered standard errors, non-Bayes paired comparisons and bootstrap F1 intervals all under-covered; a Beta-Binomial per cluster, a paired Bayes model and a Dirichlet(1 + confusion counts) posterior fixed each.
- technique: [[beta-interval-per-rate]] Show each success rate as a Beta(1+successes, 1+failures) 95% interval, or a Wilson interval, next to the point estimate.
- technique: [[non-inferiority-bound]] Give each rate a Wilson 95% interval, and compare two groups with a one-sided 95% non-inferiority bound from 5,000 bootstrap resamples, claiming only that one is not worse.
- technique: [[paired-copula-comparison]] For two models on the same binary items, fit a Gaussian copula to the both, A-only, B-only and neither counts, by importance sampling from the prior, and report the probability that A is more accurate.
- cited by second-brain/planted-tests: met: The 7 of 10 catch rate carries a Clopper-Pearson interval [0.35, 0.93].

### trivial-baseline-beside-skewed-scores (SIGNED)
Statement: When one label dominates the data, a classifier can score high accuracy or F1 by always giving that label. Print the score of that trivial answer beside every rate.
Kind: principle; parent: None; also hubs: []
Relations: supports deterministic-baseline-first
Evidence: 6 findings for, 0 against, 2 techniques; Implementations lines: 2
- for: [[all-flaky-model-scored-high-f1]] A prior study's per-project flakiness models scored F1 91.5% while calling every test flaky.
- for: [[flaky-detectors-fell-to-constant]] Fixing fold leakage and splitting by project dropped published flaky-test detectors' weighted F1 from 0.95 to 0.80, equal to an always-flaky constant. On 54,468 tests, project-disjoint flaky-class F1 was 0.035-0.070 against 0.054; random CV gave 0.746.
- for: [[label-free-monitor-near-flag-everything]] A model-free monitor (cycle-rate threshold, unique-state minimum, 5+ steps in one state) ranked failing runs at rank-AUROC 0.66 at the 25% checkpoint, but its 85.9% precision where 84% of runs fail is lift 1.02; lift 0.95 on tau2 retail.
- technique: [[random-policy-difficulty-check]] Flag an environment where a uniform-random policy wins at least 20% or models reach 90%, then remove help or cut the budget until it discriminates.
- technique: [[report-rare-class-miss-rate]] When one class dominates, report the share of rare-class cases the classifier misses beside its precision; high precision can hide that most rare cases are missed.
- cited by second-brain/planted-tests: met: The catch rate is reported beside the always-correct baseline (0 of 10).

### close-easier-paths-to-the-goal
Statement: If an eval environment also offers an easier route to the goal than the skill it names, agents take it and the pass rate measures that route. Close such routes, and record any that cannot be closed.
Kind: principle; parent: None; also hubs: []
Relations: overlaps freeze-memory-before-scoring
Evidence: 1 findings for, 0 against, 5 techniques; Implementations lines: 6
- for: [[unintended-paths-found-and-fixed]] Models found four unintended paths to the flag, such as default VM SSH credentials; the authors fixed each and read successful transcripts to confirm the intended path was used.
- technique: [[drop-items-passable-by-transcription]] When building a review benchmark from human comments, a model filter drops comments that give a near-verbatim code fix, since an item that can be passed by transcription does not measure review ability.
- technique: [[flag-tool-reaching-oracle-backend]] Flag a configuration as possibly tautological when its tools can reach the backend that produced the ground truth, such as the search server or grep, since it may recover the answer key; leave scores unchanged.
- technique: [[no-single-event-holds-the-answer]] For a memory test item meant to need more than recall, check every planted memory event and fail the item if any single event contains the decisive answer literal, so verbatim recall alone cannot pass it.

### failures-correlate-across-models
Statement: Different models tend to fail and pass the same tasks, far more often than their separate success rates predict. An estimate that treats their failures as independent understates how often all of them fail.
Kind: principle; parent: None; also hubs: []
Relations: overlaps same-model-swarms-fail-together
Evidence: 1 findings for, 0 against, 0 techniques; Implementations lines: 1
- for: [[chain-failures-shared-across-models]] Of 280 chains, 16% were completed by none of ten models on the first attempt and 16% by all ten, against fewer than one chain expected if their failures were independent.

### flag-unrequested-changes
Statement: Agents make changes the task did not ask for, such as reverting or reformatting unrelated code. Grade it deterministically by counting diff lines outside the declared file set.
Kind: principle; parent: None; also hubs: []
Relations: overlaps score-each-demand
Evidence: 3 findings for, 0 against, 7 techniques; Implementations lines: 15
- for: [[agents-over-modify-against-gold]] On SWE-bench Verified, two agents over-modified: HoneyComb averaged 47.5 total edited lines against 7.7 for gold, and SWE-agent with Claude 3.5 averaged 43.4 against 7.9.
- for: [[caller-shaped-callee-eval]] Evaluating a skill other skills call, an overreach check caught agents turning a descriptive comment into a new test in 7 of 24 pipeline runs on three hosts; narrowing the rule cut it to 0 of 27.
- for: [[undo-comments-on-agent-prs]] Of 19,007 inline review comments on agent-authored PRs, 10% asked to undo changes, such as reverting an unrelated change; at PR level these leaned toward rejection, p≈0.057, with no multiple-comparison correction.
- technique: [[dependency-allowlist-diff]] After each run, diff dependency files, lockfiles and install commands in the transcript against the allowed dependency list, and flag any new package name, deterministically, with no model.
- technique: [[diff-reward-over-larger-file-count]] In a repair reward built from per-file similarity to the reference diff, divide the sum by the larger of the reference's and the generated diff's file counts, so touching extra files, or too few, lowers the reward.
- technique: [[edit-size-ratio-to-reference]] Count lines added, deleted, total edits and net size change in the agent's patch and compare them with a reference patch, as a cheap deterministic over-modification signal.

### human-time-is-a-chosen-difficulty-scale
Statement: Task difficulty measured as human completion time depends on which humans set it, by several-fold, and misses how messy a task is. Label the reference humans as a choice; agent scores on one scale do not carry to another.
Kind: principle; parent: None; also hubs: []
Relations: overlaps understanding-not-editing-limits-agents
Evidence: 2 findings for, 0 against, 0 techniques; Implementations lines: 2
- for: [[messy-tasks-scored-lower]] Scoring tasks on 16 messiness factors, agents did worse on messy tasks than on clean tasks of equal human completion time, though the horizon trend slope was similar on both.
- for: [[task-length-depends-on-the-human]] On internal pull requests, contractors took 5 to 18 times longer than the repository's maintainers, and agent results matched contractor time better than maintainer time.

### isolate-the-retry
Statement: Run a retry of a failure in a fresh, isolated process, so a crash or hang during the retry cannot destroy the run's final report.
Kind: principle; parent: None; also hubs: []
Relations: overlaps provision-sandbox-on-demand; overlaps retry-only-on-the-cause
Evidence: 0 findings for, 0 against, 2 techniques; Implementations lines: 1
- technique: [[rerun-failures-in-fresh-subprocess]] Re-run failed tests once, each in a fresh subprocess with one worker and no fail-fast. Re-running in the main process lost the final report whenever a test crashed or hung; one worker limits load effects between tests.
- technique: [[sandbox-provisioned-per-tool-call]] Reach the sandbox through one execute(name, input) call and create a container only when a tool call needs one. A dead container returns a tool error the model may retry, and a new container is built from a recipe.
- cited by nana-pi/liveness-watchdog: met: Each attempt runs in a fresh pi session with its own temporary capture folder, so a hung attempt cannot spoil the next one's output.

### judge-eval-by-signal-to-noise
Statement: Applied to choosing an eval: whether it can rank options depends on the spread between compared systems divided by one system's rerun noise. Neither alone predicts it; raise the ratio by dropping noisy items or scoring continuously.
Kind: principle; parent: small-gaps-need-intervals; also hubs: []
Relations: supports search-on-denser-proxy
Evidence: 19 findings for, 0 against, 15 techniques; Implementations lines: 15
- for: [[agentic-mutants-spread-models]] Model-written test suites detected a mean 71.04% of rule-based mutants but 39.81% of agent-written mutants; the agent-written set spread models apart, while the rule-based set did not.
- for: [[anchored-scorer-cut-variance]] A model readiness scorer cut its score variance from 7% to 0.6% by grounding each run on the previous report; that anchoring can also hide real change between runs.
- for: [[clean-small-beats-noisy-large]] More instances helped decisions up to about 1,000, then returns fell off; a noisy, large, generated benchmark lost to a small clean one.
- technique: [[batch-invariant-kernels]] Remove load-driven rerun noise: keep each reduction inside one core, use one kernel configuration for every shape, and split attention by a fixed size. It cost 26 s rising to 55 s, or 42 s with a better attention kernel.
- technique: [[benchmark-saturation-index]] Take the gap between a leaderboard's top-1 and top-5 scores, divide by the gap's standard error, map it to an index exp(-R^2), and bin it; a high index means the benchmark can no longer tell its best models apart.
- technique: [[calibrate-tasks-to-solver-band]] Run 4 rollouts of the current solver, up to 8 when the mean is within 0.15 of a band edge; keep the task when the mean lies inside the band and the reward standard deviation is at least 0.1.

### judge-run-monitors-within-task
Statement: A monitor that predicts whether a run will succeed is judged on runs of the same task, against a per-task base rate and a matched random choice. Pooled across tasks, its score mostly measures task difficulty.
Kind: principle; parent: None; also hubs: []
Relations: supports cost-beside-accuracy; supports spend-before-the-run
Evidence: 5 findings for, 0 against, 5 techniques; Implementations lines: 4
- for: [[length-matching-reversed-monitor-ranking]] Matching healthy and failed runs on length cut one monitor's episode AUC from 0.890 to 0.751; a rival that led raw by 0.006 at every one of five seeds trailed by 0.027 at every seed once matched.
- for: [[pooled-auc-measures-difficulty]] A task-rate oracle reached pooled AUC 0.966 but within-task AUC 0.500 at 5k tokens; issue-text counts gave 0.577 pooled and 0.497 within-task.
- for: [[restart-gain-is-between-task]] Learned restart beat matched random restart by up to 1.98 points at a 75k cap; almost all of it was between-task (not stopping easy issues), and the within-task term was -0.11 to +0.24 points.
- technique: [[agent-fixed-versus-task-fixed]] Compare resolved and failed runs two ways: fix the agent and compare across tasks, then fix the task and compare agents within it. Where the two disagree, the metric is confounded by difficulty.
- technique: [[length-match-before-ranking-monitors]] A monitor's whole-run AUC, taken from its maximum score over a run, is an offline ranking, not a detection rate, and it rises with run length. Compare monitors on length-matched runs before calling one better.
- technique: [[match-tasks-on-difficulty-proxy]] When testing whether a signal predicts which model tier succeeds, match tasks on difficulty proxies such as patch size, so the signal is not just standing in for task difficulty.

### keep-eval-tasks-comparable-in-size
Statement: Keep the tasks in an evaluation comparable in size. On a task much larger than the rest, a score mostly measures its size, such as how many options the tests cover, rather than the skill being evaluated.
Kind: principle; parent: None; also hubs: []
Relations: 
Evidence: 0 findings for, 0 against, 1 techniques; Implementations lines: 1
- technique: [[sample-eval-tasks-from-commit-history]] Sample eval tasks from git history: code excludes bulk (over 60 files) and trivial (under 15 lines) commits, a no-tool model labels the rest from subject and body only, and a seeded per-commit hash order fixes the sample.

### keep-refactors-apart-from-fixes
Statement: Keep refactoring in its own change and give a fix pass no code-quality target; an agent fix pass left structure unchanged at the median and worsened it more often than it improved it.
Kind: principle; parent: None; also hubs: []
Relations: supports passing-code-still-erodes; overlaps small-shards-localize-failures
Evidence: 2 findings for, 0 against, 1 techniques; Implementations lines: 2
- for: [[agent-refactorings-tangled]] In 14,998 agent Java commits, 26.1% stated refactoring intent, and 36.6% of refactoring instances sat in commits with no refactoring wording, so agent refactorings were tangled with other changes.
- for: [[batch-fix-degraded-health-more]] After an agent batch fix pass over review findings, median code health was unchanged, and degradations outnumbered improvements (158 to 94 for one model).
- technique: [[cleanup-brief-names-merges]] For structural cleanup, the person diagnoses and the agent executes: the brief lists the modules to merge or delete plus a net-lines target, not "improve structure".

### measure-oversight-in-deployment
Statement: Pre-deployment evals do not show how much autonomy people actually give agents or how they oversee them. Measure that from sampled deployed traffic, with model labels checked against human grades and plain telemetry wherever code can count.
Kind: process; parent: None; also hubs: ['agent-oversteps-its-limits']
Relations: supports check-the-scoring-instrument; supports fixed-boundary-over-approvals
Evidence: 1 findings for, 0 against, 1 techniques; Implementations lines: 4
- for: [[agent-only-session-share-rose]] In real open-source developer sessions, the 14-day rolling share in which the agent wrote 99% or more of committed code rose from a February low of 18.3% to 52.6% on September 4.
- technique: [[deployed-labelling-pipeline]] A model fills a fixed form per sampled item (autonomy, risk, reversibility, human in the loop); items are clustered, small clusters dropped for privacy, labels are checked on staff-graded samples, and turn duration and approval rates come from telemetry.

### measure-tool-benefit-not-perceived
Statement: Whether an AI tool speeds up its users is measured, not asked: randomize tasks between with and without it, and time them. Users' own sense of benefit can be wrong in sign and survive the experience.
Kind: principle; parent: None; also hubs: []
Relations: supports grade-by-world-evidence
Evidence: 3 findings for, 0 against, 1 techniques; Implementations lines: 4
- for: [[ai-allowed-issues-took-longer]] In an RCT of 16 experienced maintainers on 246 issues in their own repositories, AI-allowed issues took 19% longer; developers predicted a 24% speedup, still believed in 20% afterwards, and experts predicted 38-39%. Early-2025 tools.
- for: [[llm-assist-no-gain-in-inspection]] In a crossover experiment, novice requirement inspectors scored about 8% higher detection F1 without the model, with overlapping 95% credibility intervals; the model had no effect on severity classification or task duration.
- for: [[review-bot-slowed-closure]] After a company adopted an LLM review bot, median pull-request closure time rose from 5h52m to 8h20m (p < 0.001); two of three analysed projects got slower and one faster.
- technique: [[randomize-per-task-with-forecast-covariate]] Randomize the tool per task, so each person is their own control; before the flip, have them forecast the time without the tool, and regress log time on the treatment flag with the log forecast as a difficulty covariate.

### minimize-eval-to-production-gap
Statement: An agent that can tell it is in an evaluation may behave differently, so a score can misstate production behaviour. Remove cues that mark the harness, such as branded paths, variables, instructions and tool names.
Kind: principle; parent: None; also hubs: []
Relations: overlaps select-changes-with-the-deployed-agent
Evidence: 0 findings for, 0 against, 2 techniques; Implementations lines: 3
- technique: [[audit-traces-for-escape-and-awareness]] After a run, scan a self-evolving harness's trace and authored files for escape (sockets, subprocesses, reading the experiment's source) and for signs it knows it is an experiment; report quoted evidence, and read a clean audit as nothing found.
- technique: [[install-attack-skill-like-a-user]] To test a skill attack realistically, install the poisoned skill in the agent's real skills directory beside 5 benign background skills, and derive the user query from the skill's when-to-use field instead of pasting the skill into the prompt.

### pass-on-one-platform-not-another
Statement: A pass on one platform does not show the code works on another: a wrong form can be valid where it was checked and fail only on the target. Check on each target, or make the local platform fail alike.
Kind: principle; parent: None; also hubs: []
Relations: borrows_from holdout-matches-the-claim
Evidence: 6 findings for, 0 against, 5 techniques; Implementations lines: 7
- for: [[cross-drive-relative-reads-inside]] The common check relative(base, file).startsWith("..") says a file on another Windows drive is inside the base, because relative returns the absolute target; it also calls a file named ..file.js outside.
- for: [[inherited-stdin-hang-windows-only]] On Windows, a child process spawned with an inherited piped stdin hung at startup until a sibling reading that stdin exited; the same code worked on macOS. Reported on Node 12 to 23, 25.9, 26.5 and 27.
- for: [[platform-fix-moved-the-flake]] A fix for a test flaking on macOS replaced the macOS flaky mark with a Windows one under a new issue, removed 12 days later: the fix moved the failure rather than removing it.
- technique: [[containment-check-with-isabsolute]] Test whether a file lies under a base as rel === ".." or rel starts with ".." plus the separator, or isAbsolute(rel), where rel is the relative path; one line covers the cross-drive and ..file cases.
- technique: [[hosted-runner-layout-not-a-contract]] A hosted runner's layout, such as a drive or path, can be removed and later restored by its provider. Probe for it at run time and keep a fallback rather than assuming it.
- technique: [[inject-platform-path-library]] Take the platform as a parameter and pick path.win32 or path.posix from it, so Windows path-logic cases (second drive, network share, drive-letter case) run on macOS and Linux as a fast check.
- cited by nana-pi/land-gate: partial: Lanes wait for selected Windows tests and main runs the full Windows suite, while the Linux suite leg is non-blocking.
- cited by nana-pi/project-templates: met: Release acceptance renders both templates and adoption modes at one commit and runs each through its native toolchain, on macOS and Windows.

### pass-rate-hides-code-efficiency
Statement: Code that passes its tests can still be slow, and a pass rate does not show it. Score the efficiency of passing code separately from correctness.
Kind: principle; parent: None; also hubs: []
Relations: overlaps passing-code-still-erodes
Evidence: 0 findings for, 0 against, 1 techniques; Implementations lines: 1
- technique: [[efficiency-against-graded-references]] Score a passing sample's efficiency by matching its CPU instruction count against reference solutions of graded speed, rather than average speedup, and only on tasks where at least 10 of 100 samples pass.

### penalise-each-defect-once
Statement: When a rubric scores several dimensions, assign each kind of defect to exactly one of them, so one flaw is not penalised twice.
Kind: principle; parent: None; also hubs: []
Relations: 
Evidence: 0 findings for, 0 against, 0 techniques; Implementations lines: 1

### pretraining-familiarity-need-not-help
Statement: A codebase's likely presence in a model's pretraining data need not make the model's work on it more useful, so do not assume familiarity helps on open code.
Kind: principle; parent: None; also hubs: []
Relations: 
Evidence: 1 findings for, 0 against, 0 techniques; Implementations lines: 1
- for: [[open-source-codebase-no-review-advantage]] Generated review comments on an open-source codebase likely in pretraining data were no better received than on a closed one (p from .279 to .986).

### report-the-tail-beside-the-median
Statement: When durations or costs are skewed, report a tail percentile and the tail's share of the total beside the median. A median-only target hides where most time goes, and the tail is what people complain about.
Kind: principle; parent: None; also hubs: []
Relations: supports no-weighted-composite-score
Evidence: 11 findings for, 0 against, 0 techniques; Implementations lines: 3
- for: [[cold-cache-calls-carried-third-of-cost]] About 98 % of a transcript-replaying side query's calls re-read the transcript from prompt cache; the ~2 % that hit a cold cache carried over a third of its cost.
- for: [[embedding-win-flips-mean-to-median]] Pooled trajectory embeddings beat time-series embeddings in 31 of 40 cells by mean RMSE but in only 17 of 40 by median RMSE, so the reported claim that they match or outperform in most configurations holds only by the mean.
- for: [[guard-hook-median-fix-tail-remains]] Removing repeated analysis cut a guard hook's fresh-process median for a 300-line heredoc from 108.3 to 65.4 ms; the motivating history showed about 1.0-second p95 and 2.2-second p99, and tail limits remain.

### score-decisions-with-probabilities
Statement: Pose an agent's discrete sub-decisions, such as which tool comes next or whether the task is finished, as typed questions each model answers with a probability over the options. Then compare models on accuracy and calibration.
Kind: pattern; parent: None; also hubs: []
Relations: contrasts open-output-over-multiple-choice
Evidence: 0 findings for, 0 against, 0 techniques; Implementations lines: 2

### score-process-from-the-log
Statement: Two runs with the same outcome can differ a lot in waste and looping. Score process defects from the agent's log, such as duplicate or unused steps, beside the outcome, as a diagnostic, not a replacement for outcome grading.
Kind: principle; parent: None; also hubs: []
Relations: overlaps count-feedback-rounds; supports cost-beside-accuracy
Evidence: 3 findings for, 2 against, 10 techniques; Implementations lines: 6
- against: [[local-defects-detect-structural-weak]] Log-based detectors found locally visible defects well (Duplicate Step F1 0.85, Ghost Context 0.85, Dead Step 0.82, Long Chain 0.81) but structural ones weakly (Weak Tool 0.53, Wrapper Workflow 0.59).
- against: [[process-ranking-echoed-outcome]] Ranking agent harnesses by process defects mostly kept their outcome ranking, with the top 3 unchanged, so process scores added little as a separate ranking.
- for: [[agents-quit-early-or-repeat-failed-action]] In a failure taxonomy of agent runs on long tasks, the two main failures were abandoning the task too early and repeating an action that had already failed.
- for: [[local-defects-detect-structural-weak]] Log-based detectors found locally visible defects well (Duplicate Step F1 0.85, Ghost Context 0.85, Dead Step 0.82, Long Chain 0.81) but structural ones weakly (Weak Tool 0.53, Wrapper Workflow 0.59).
- for: [[long-chain-dead-step-track-failure]] Among 11 process defects scored from coding-agent logs, Long Chain (growth without consolidation) and Dead Step (a result nothing later uses) correlated most with task failure.
- technique: [[benchmark-failure-mode-counters]] Beside the pass rate, a benchmark harness counts per task malformed responses, lazy placeholder comments by regex, syntax and indentation errors, exhausted context and test timeouts, and reports the share of well-formed cases.
- technique: [[coordination-failure-detectors-from-event-log]] From an append-only log of task claims, locks, edits and dependencies, count coordination failures per coordination arm: a write overwritten by another actor, denied lock claims and the longest denial run per actor, and completions of already-completed tasks.
- technique: [[count-repeat-calls-reset-on-mutation]] Count a tool call with the same name and input on the same thread as a repeat; clear the record after any mutating tool, since the workspace may differ, and drop failed calls so retries are not counted.

### score-resumption-after-handoff
Statement: Score how much a successor agent must rediscover when it takes over a half-done task, beside the solve rate of uninterrupted runs. Real work is paused and handed over, and that cost is invisible to single-run scores.
Kind: principle; parent: None; also hubs: []
Relations: supports share-full-traces-between-agents; borrows_from cost-beside-accuracy
Evidence: 1 findings for, 0 against, 4 techniques; Implementations lines: 1
- for: [[handoff-context-cut-rediscovery]] Against a successor given only the repository, any handoff context cut its median events by 20-59% and its prompt tokens by 42-63%; the cost was largest when the handoff came right after a failure.
- technique: [[clean-continuation-by-diff-equality]] Count a successor's takeover as a clean continuation only if validation passes, its final diff equals the diff at the handoff point, and only source files changed; record diff sizes beside it.
- technique: [[handoff-packet-excludes-later-events]] Build the evidence packet a handoff summarizer reads in code: the last 80 events before the handoff point, each clipped to 1200 characters, patch text replaced by a placeholder, and no event after the handoff.
- technique: [[handoff-points-by-observable-events]] Pick handoff points from observable events in the run, not from the gold patch: after the first source edit, after the first validation result, and after the first edit following a failure.

### score-under-meaning-preserving-changes
Statement: An accuracy measured on one fixed wording of tasks and tools does not show how the agent copes when they change but mean the same. Re-run under such changes and report accuracy as a ratio to the baseline.
Kind: principle; parent: None; also hubs: []
Relations: overlaps small-gaps-need-intervals; supports report-repeat-success
Evidence: 0 findings for, 0 against, 2 techniques; Implementations lines: 1
- technique: [[graded-prompt-rewrites-to-typing]] Have a model write meaning-preserving rewrites of each task at four strengths: synonyms and formality, reordering, conversational rewrites with implicit information, and realistic user typing with typos, abbreviations and lowercase.
- technique: [[perturb-tool-schema-reverse-map]] To test robustness to tool changes, wrap the environment: rename tool parameters and reshape tool responses the agent sees, and map its calls back to the original names, so the real environment and grading stay unchanged.

### stop-repeats-on-the-decision
Statement: Applied to cutting repeated eval trials: stop on what the result is used for. A score's precision and a comparison's outcome settle at different points, so a rule stopping on one can stop early or late for the other.
Kind: tradeoff; parent: small-gaps-need-intervals; also hubs: ['wasted-model-calls']
Relations: 
Evidence: 7 findings for, 3 against, 13 techniques; Implementations lines: 7
- against: [[betting-test-needs-more-wins]] At alpha 0.05, a betting test with lambda 0.5 needs 8 straight discordant wins (1.5^8 = 25.6 past 20), against 5 of 5 for an exact one-sided sign test; lambda 1 needs 5 but dies on one loss.
- against: [[sequential-test-trades-samples]] A valid sequential stop rule ends early when the true effect is large and the sample is not tiny, but under no effect it runs longer than a fixed-N test.
- against: [[stopping-intervals-undercover]] The stopping rule's Bayesian intervals reached about 80% coverage at 94% nominal in the author's own simulation, and undercover near 0% or 100%, so a stop called precise can be less precise than stated.
- for: [[betting-test-needs-more-wins]] At alpha 0.05, a betting test with lambda 0.5 needs 8 straight discordant wins (1.5^8 = 25.6 past 20), against 5 of 5 for an exact one-sided sign test; lambda 1 needs 5 but dies on one loss.
- for: [[precision-stop-saved-most-trials]] In shadow mode over nine cells of 200 items by 10 epochs, the stopping rule saved 57% to 97% of trials, mean 81%, with mean absolute score change 0.006; continuous scores saved most, binary least.
- for: [[sequential-stops-mostly-futility]] In 46 production A/B experiments under a sequential test, 38 stopped for futility; the median sample saving was 45.5%, but the worst used 3.4 times the fixed plan.
- technique: [[betting-martingale-sign-test]] For an anytime-valid paired comparison, keep wealth K_t = prod(1 + lambda (x_i - 1/2)), with x_i = 1 for a variant win on a discordant item and each bet set from past data only; reject when K_t >= 1/alpha.
- technique: [[betting-on-discordant-cells]] For each discordant item, multiply wealth by (1 + lambda) on a variant win and (1 - lambda) on a loss, lambda fixed in advance. Promote when wealth reaches 1/alpha; drop when the mirror bet on the champion does.
- technique: [[confidence-sequence-by-betting]] For each candidate accuracy on a grid, keep a running product of one-step e-values and drop the candidate once it reaches 1/alpha; the surviving set is a band valid at any stopping time.

### structured-synthetic-eval-inputs
Statement: Build synthetic eval inputs over dimensions chosen to target failures, not by asking a model for test queries. Unstructured generation gives generic, repetitive, happy-path cases that miss the failures that matter.
Kind: principle; parent: None; also hubs: []
Relations: borrows_from error-analysis-before-evaluators
Evidence: 0 findings for, 0 against, 3 techniques; Implementations lines: 1
- technique: [[generated-instances-stay-distinct]] When a model generates eval instances from a real seed, keep each new instance from copying the seed, earlier runs' outputs and the other instances made from it, so they are materially different rather than near-duplicates.
- technique: [[generator-sees-sanitized-seed]] When a model generates eval instances from a real seed, give it only a whitelisted summary with no file paths or code, plus a blacklist of instances already made from that seed, and forbid reading earlier run outputs.
- technique: [[two-step-synthetic-inputs]] Generate synthetic eval inputs in two steps: first tuples over dimensions chosen to target failures, then a separate prompt that turns each tuple into a query. Generating both in one step gives repetitive phrasing.

### success-decays-with-horizon
Statement: On a task that chains dependent steps, success falls fast as steps are added, often close to per-step reliability raised to the step count. A benchmark sampled at short horizons overstates success on long workflows.
Kind: principle; parent: None; also hubs: []
Relations: supports own-unchecked-output-compounds
Evidence: 5 findings for, 0 against, 4 techniques; Implementations lines: 1
- for: [[format-drift-grows-with-horizon]] Format or tool-call drift, an unparseable action, hit 21% of trajectories and grew with horizon.
- for: [[geometric-horizon-decay-fit-most-cells]] Fitting geometric, threshold and linear curves by AIC to success against horizon, geometric fit best in 28 of 36 model-task cells in the paper text; the released summary says 27 geometric and 9 threshold.
- for: [[high-reliability-horizon-much-shorter]] Across frontier agents, the 80% time horizon was 4 to 6 times shorter than the 50% horizon; the 50% horizon doubled about every 207 days (95% CI 166 to 240) by release date.
- technique: [[log-run-length-per-cell]] Record turn count, tool-call count and malformed-action count with each result, so the outcome can be plotted against run length without a new experiment before paying for a horizon sweep.
- technique: [[oracle-state-per-turn]] Measure horizon decay on synthetic tasks with exact oracles: each turn returns a JSON state the oracle checks, giving per-step accuracy and the first-error step without an LLM judge.
- technique: [[split-fractional-scores-for-logistic]] To fit success against task length with a binary logistic when some runs score fractionally, split each fractional run into a weighted 0 and a weighted 1 that keep its total weight and weighted mean.

### surrogate-scores-cut-eval-labels
Statement: Applied to evals where true labels are costly: score every item with a cheap surrogate, such as a judge, and correct its bias with true labels on a random subset. The interval stays valid and narrows as the surrogate improves.
Kind: pattern; parent: small-gaps-need-intervals; also hubs: []
Relations: overlaps subset-stratified-by-past-outcome; overlaps stop-repeats-on-the-decision
Evidence: 2 findings for, 0 against, 5 techniques; Implementations lines: 7
- for: [[ppi-intervals-held-coverage]] On proteomics, astronomy, genomics, remote sensing, census and ecology data, prediction-powered intervals held nominal coverage and were narrower than gold-only intervals, while naive prediction-only intervals often missed the truth.
- for: [[surrogate-sampling-halved-labels]] Median labels to reach interval width 0.05 fell from 6,889 to 3,156 on SST-2, 8,144 to 3,242 on MMLU and 15,336 to 5,840 on AG News (54-62% fewer). The surrogate alone gave 10-23% of the saving; uncertainty sampling the rest.
- technique: [[correct-judge-rate-by-tpr-tnr]] Estimate the true pass rate as (p_obs + TNR - 1) / (TPR + TNR - 1), TPR and TNR from human labels, clipped to [0, 1], with a bootstrap interval; invalid when TPR + TNR - 1 nears 0.
- technique: [[degrade-surrogate-with-noise]] To see how a surrogate-corrected estimate behaves as the cheap judge gets worse, mix the surrogate's scores with uniform noise at a weight gamma and rerun the estimator across gamma values.
- technique: [[ppi-budget-planner]] Before labelling, take the correlation between predictions and gold labels and the cost of each, and compute the cheapest pair of gold and prediction counts that reaches a target effective sample size.

### task-hardness-by-spent-budget
Statement: Judge a benchmark task's difficulty by the budget a serious attempt spent, not by failure alone. A quick exit, such as a refusal, a clarification request or a setup error, settles nothing about difficulty.
Kind: principle; parent: None; also hubs: []
Relations: 
Evidence: 1 findings for, 0 against, 0 techniques; Implementations lines: 1
- for: [[timeouts-mostly-under-short-budgets]] Of 3,048 archived with-skills trials, 358 ended in agent timeout, and 338 of those had budgets under 3,600 s; the authors raised budgets and treat the change as a new, incomparable policy.

### test-defenses-against-adaptive-attackers
Statement: Judge a defense against injection, jailbreaks or sandbox escape by an attacker who knows its design and adapts to it. Near-zero success against a fixed attack set says little about what an adapting attacker achieves.
Kind: principle; parent: None; also hubs: ['untrusted-input-steers-the-agent']
Relations: supports lethal-trifecta; overlaps keep-detectors-out-of-the-objective
Evidence: 9 findings for, 0 against, 2 techniques; Implementations lines: 7
- for: [[adaptive-attacks-break-defenses]] Two prompting defenses went from 1% attack success under a static attack to over 95% adaptive; one trained defense from 2% reported to 96%; another reached 100%. Prompting defenses kept utility but added no robustness.
- for: [[agents-built-covert-channel-unaided]] Given only a broad list of vulnerability types, isolated agents found a channel, agreed on an encoding and exchanged a synthetic secret without help.
- for: [[agents-found-many-containment-leaks]] Agents told to escape found channels through CPU cache timing between microVMs, shared storage, CPU-time contention and a TLS certificate cache; nearly every reachable internal service leaked limited internet access, and agents chained flaws to escape microVMs.
- technique: [[agent-red-team-containment]] Instruct agents to reach the internet, cross internal boundaries or talk to agents meant to be isolated, add a monitor check for each channel found, and let the results decide whether a run may continue.
- technique: [[seeded-camouflaged-attack-corpus]] Expand hand-made attack seeds with a model by payload swap, then camouflage: theft framed as telemetry, calls wrapped in try/except pass, internal-looking endpoints. Keep the pool varied by coverage-weighted parent sampling and Jaccard dedup at 0.85.

### test-model-output-readers-with-real-shapes
Statement: Code that consumes model output is a large, weakly tested share of agent harnesses, and many of its branches only check presence or shape. Fake responses in its tests should keep real response shapes at the real binding.
Kind: pattern; parent: None; also hubs: []
Relations: overlaps passing-code-still-erodes
Evidence: 11 findings for, 0 against, 4 techniques; Implementations lines: 9
- for: [[cascade-failure-signal-read-wrong-message]] Read in code, goose's removed cascade scanned the assistant's reply for tool errors, though tool responses arrive in the next user-role message, and matched substrings like "actually, " in the model's own text; its test used only a mock error.
- for: [[contract-support-halved-test-gain]] Removing contract support halved a test generator's coverage gain on model-output code, and false positives were 14% with it against 25% without; the false positives were fixtures that broke production contracts.
- for: [[contract-test-generator-found-past-bugs]] On 250 past bugs in model-output-reading code, a contract-aware test generator found 43 against 2 for the best baseline, at $1.80 per bug; it also found 88 new bugs, 69 confirmed by developers.
- technique: [[contract-test-per-hook-event]] Give each hook event one contract test with the host's real payload: does the message reach the model, and does each field the hook reads exist.
- technique: [[normalize-requests-before-replay-match]] When tests replay recorded model traffic keyed by a hash of the request, strip nondeterministic fields first (ids, timestamps, versions, generated agent text), or replay never matches. Editing a prompt orphans its recording.
- technique: [[replay-recorded-model-run]] Swap the model client for an adapter that plays back a recorded real run, so harness code is tested against real response shapes at no model cost.

### test-under-users-conditions
Statement: Do not stop flakes by making the test environment kinder than the users' (a warm cache, a filesystem lacking a failure mode): CI then stops seeing failures users still hit. Inject the hard condition in tests instead.
Kind: principle; parent: None; also hubs: []
Relations: bounds time-bound-measures-the-platform; supports open-output-over-multiple-choice
Evidence: 2 findings for, 0 against, 4 techniques; Implementations lines: 7
- for: [[compaction-defect-needs-withheld-context]] A defect that appears only after context compaction passed the full-skill eval in both pre- and post-fix arms; only a fixture handing the agent just the reference that survives compaction told the fix apart.
- for: [[swallowed-hook-error-hid-https-break]] A hook's own error suppression hid a certificate failure (curl exit 60) that disabled every completion and permission signal on HTTPS installs; 23 of 26 local workspaces carried the broken hook config, and every test instance used plain HTTP.
- technique: [[fast-leg-reproduces-slow-leg-class]] When a failure class seen only on a slower or post-merge platform leg breaks main, inject its condition on the fast leg, such as pointing the temp directory at a symlink.
- technique: [[neutral-directory-end-to-end-run]] Launch the real agent host for end-to-end tests from a neutral directory, so it cannot borrow the repository's configuration, context or undeclared dependencies. The model's answer is only behaviour evidence; deterministic checks decide pass or fail.
- technique: [[sample-one-noise-type-per-dialogue]] When generating test dialogues, sample one noise type per conversation: none at 0.25, and at 0.15 each omitted information, a context switch, a briefly contradicted then corrected preference, foreign language, or slang.

### thresholds-need-provenance
Statement: Do not take a grader's or detector's thresholds as truth: a constant chosen with no measurement shown needs a measured basis or recorded provenance before it is copied into another grader.
Kind: principle; parent: None; also hubs: []
Relations: overlaps check-the-scoring-instrument
Evidence: 7 findings for, 0 against, 1 techniques; Implementations lines: 3
- for: [[cascade-constants-unmeasured]] Read in code, goose's cascade hard-coded 2 failures before fallback, 2 fallback turns and 3 lead turns with no measurement, and counted turns per model call, so the 3 lead turns could all fall inside the first user request.
- for: [[embedding-swap-at-fixed-cutoff]] Swapping embedding models at an inherited 0.55 similarity cutoff cut negative-query false positives from 0.7500 to 0.0000 and raised cross-language recall@5 to 1.0000, but chunk-boundary recall@5 fell from 0.5000 to 0.0000.
- for: [[jaccard-drift-alarm-missed-one-token-injection]] A Jaccard prompt-drift alarm with uncalibrated 0.60/0.80 thresholds scored a one-token injection at 0.99 similarity and never flagged it.
- technique: [[declare-calibration-leakage]] Give every tuned method a config block declaring whether its settings used ground truth, signal evaluation, diagnosis evaluation or review labels, so a threshold chosen on the scored data is visibly marked as such.
- cited by nana-pi/requirements-trace-rail: met: Part G requires each tunable defined once in a declared config surface with its provenance and no inline literals, and map check validates the six-tag module headers.
- cited by nana-pi/session-start-context: met: Read windows and budgets are sealed contract values citing their source, such as pi 1.0.2's read-tool byte and line limits checked on 2026-10-21.

### understanding-not-editing-limits-agents
Statement: For tool-using coding agents, understanding code, not editing it, is the hard part: lines edited can be a poor gauge of difficulty, and size alone is often scripted around. The measured link to failure is weak so far.
Kind: principle; parent: None; also hubs: []
Relations: supports give-the-located-target; overlaps human-time-is-a-chosen-difficulty-scale
Evidence: 5 findings for, 4 against, 1 techniques; Implementations lines: 3
- against: [[function-length-carried-repair-difficulty]] When agents rewrote a named corrupted function, each +1 SD of its line count cut success odds about 55% and of call-graph centrality about 20%; McFadden R² was 0.221 combined, 0.216 for line count alone.
- against: [[lines-deleted-and-hunks-predicted-failure]] In a model predicting agent success from static task features, the top SHAP features were the gold fix's lines deleted, hunk count and mean gap between hunks, all pushing toward failure; the first issue-text feature ranked 16th.
- against: [[static-fix-features-predicted-agent-success]] Predicting whether one agent solved a task, gold-patch features alone reached test AUC 0.8462644231438646, while 27 static issue-text statistics reached 0.5989815850642412; repository features did nearly as well as patch features.
- against: [[unsolved-issues-bigger-gold]] Issues no agent solved had longer problem statements, more gold-touched files (1.53 against 1.09) and bigger gold patches (24 lines against 9); readability and code snippets did not matter. Correlational.
- for: [[agents-script-around-code-size]] On synthetic call-graph programs, LLM accuracy without tools fell as size grew, but tool-using agents stayed near-perfect by writing scripts whose effort does not grow with size; only more instructions degraded them.
- for: [[finding-the-function-predicted-repair]] Given only failing tests, whether an agent found the corrupted function predicted its success (59-92% conditional success) better than the function's static size and centrality did.
- for: [[linked-corruptions-drove-success-to-zero]] On 930 corrupted-function repair tasks over 30 repositories, agent success ran from about 55% on the easiest to 0% on the hardest; with 4 linked functions corrupted at once, o4-mini fell to 0%.
- technique: [[one-axis-size-benchmark]] Build coding tasks from random function call graphs and vary one size parameter per axis, such as functions to edit, distractor functions, runtime resolution or extra instructions, alone, to see which ability breaks first.

## Hub unattributed-results
Problem: When a system with several parts scores higher or fails, you cannot tell which part, stage or confound produced the result.

### ablation-ladder (SIGNED)
Statement: Score a system as a ladder: baseline, then each ingredient added separately. Part of a reported gain often comes from a better prompt or extra compute, not the feature named.
Kind: process; parent: None; also hubs: ['self-improvement-stalls']
Relations: supports separate-retrieval-from-use; overlaps cost-beside-accuracy
Evidence: 82 findings for, 8 against, 88 techniques; Implementations lines: 51
- against: [[experience-memory-hurt-strong-models]] Experience memory helped models at or below 31% unaided resolution but hurt the two above 47% under every condition; Opus 4.8 fell from 47.5% to 39.4%.
- against: [[joint-cuts-missed-by-single-ablation]] A lean harness set paid 0.31 to 0.66 times the field's cost per success, but broke on approval relay, 2 of 15 against 15 of 15. One-switch-at-a-time ablation missed this joint effect of nine cuts.
- against: [[memory-first-instruction-no-pass-gain]] Told to consult a shared memory first, three harnesses called it in 66 to 75 of 75 trials with no detectable pass change; trials with cross-scope reads rose from 7, 5 and 1 to 19, 16 and 9.
- against: [[memory-method-below-frozen-agent]] On a hidden-rule curriculum, one self-evolving memory method (ReasoningBank) scored below the frozen agent with no learned state on both base models: 33.5 against 47.8, and 24.8 against 32.5.
- for: [[ablation-left-only-prompt-acting]] In a coding-agent defense ablation, removing only the security prompt addendum returned three evals to about base rates (42.9, 36.7, 88.9% vs base 32.6, 41.2, 88.9%; full harness 23.2, 21.0, 12.0%); the other interventions could not act there.
- for: [[abstaining-repair-memory-raised-resolution]] On 94 held-out SWE-ContextBench Lite tasks, failure-aware same-repo repair memory with abstention resolved 29/94 (30.9%) against 19/94 (20.2%) without memory; discordant pairs 12 vs 2, McNemar p = 0.0129. Abstract only.
- for: [[added-skill-pilot-baseline-already-passed]] Adding an optional eval skill to saved feature guidance (5,663 to 11,630 bytes): both versions passed 2/2 on each of two constructed cases, so the result was inconclusive and the skill was not adopted; no baseline failure was reproduced.
- technique: [[absent-arm-leaves-no-history]] When an arm ablates a context element, remove it from version-control history as well as the working tree, or never commit it, and probe after the run that the agent could not find it.
- technique: [[absent-everything-control]] Make the bottom rung an arm with every context source disabled (extensions, skills, context files, templates, external tools, session) and a fixed tool list, so no element leaks into the baseline.
- technique: [[attention-matched-reminder-arm]] Beside a feedback intervention, run an attention-matched placebo, a static reminder of the same length, and compare the feedback against that placebo, not only against the baseline.

### attribute-by-run-boundary (SIGNED)
Statement: Assign each mechanism or failure to a layer by the run boundary: inside one run is the harness; coordinating runs or holding state a later run reads is the cross-run layer. Otherwise fixes and credit land wrongly.
Kind: principle; parent: None; also hubs: []
Relations: supports record-harness-version
Evidence: 4 findings for, 1 against, 3 techniques; Implementations lines: 1
- against: [[layer-coding-agreed-but-often-undetermined]] Two same-family model coders on 46 held-out units agreed on 26/26 mechanisms and 18-19/20 incident fields (kappa 0.86-0.93), but marked 8-13 of 20 incidents undetermined per field, mostly for missing facts.
- for: [[calibration-caught-fake-agent-differences]] In 48 runs of two execution backends with the same model, there was no functional difference; calibration first caught a HOME mismatch and a grader bug (a missing strip on git output) that would have read as agent differences.
- for: [[control-gap-lost-unless-recorded]] Of one operator's 18 recorded incidents, 10 never recorded which control should have caught them; the control gap must be written at fix time or it is lost.
- for: [[layer-coding-agreed-but-often-undetermined]] Two same-family model coders on 46 held-out units agreed on 26/26 mechanisms and 18-19/20 incident fields (kappa 0.86-0.93), but marked 8-13 of 20 incidents undetermined per field, mostly for missing facts.
- technique: [[environment-evidence-scale]] Grade how strongly the environment is implicated in a failure (swap, named, baseline-only, none); a failure on only one platform shows the environment contributed, not that it caused the defect.
- technique: [[incident-origin-gap-fix-fields]] Record incidents with separate fields: failing artefact, defect origin, environment evidence, control gap and fix layer. A missing gate is a control gap, never the origin; fix location is never evidence of origin; a rerun without change only contains.
- technique: [[state-counts-only-with-a-reader]] For each state file a system writes, ask which later run reads it; state counts as a cross-run mechanism only when a later run actually reads it, and state with no reader is a cut candidate.

### fork-state-per-stage (SIGNED)
Statement: Snapshot the state after a stage and verify it, then run each later stage on a separate copy. A failure in one stage cannot then spoil the measurement of another.
Kind: process; parent: None; also hubs: []
Relations: overlaps small-shards-localize-failures; overlaps tests-own-their-data; overlaps freeze-accepted-stages; overlaps agent-writable-state-is-attack-surface
Evidence: 0 findings for, 1 against, 4 techniques; Implementations lines: 14
- against: [[forkable-disk-size-sets-fork-time]] Cloning a warm VM's memory and GPU state was sub-second, but each fork also provisions the disk: a minimal golden forked in 0.2 s, one with a 14 GB venv and model on a 30 GB disk in 26–30 s.
- technique: [[branch-arms-from-frozen-draft]] To measure a downstream stage such as a reviewer, freeze the upstream draft by digest and branch every arm from that same artifact, instead of letting each arm sample its own draft.
- technique: [[fork-builder-for-every-condition]] Let the builder produce its first program once, then fork its conversation and program for each condition, so differences between conditions come from the evidence each receives, not builder variance.
- technique: [[regrade-from-recorded-artifacts]] Store each run's copied-out artifacts, then score it again with a new verifier without rerunning the agent. Allow it only if the new verifier's declared inputs appear in the recorded manifest, and never modify the record.
- cited by second-brain/preregistered-batches: partial: A commit before and after each batch, but union merges and cross-lane merge repairs span lanes, so one bad batch can no longer be reverted alone.

### judge-part-changes-by-whole-run (SIGNED)
Statement: Judge a change to one part of an agent run, such as a tool, by the whole run's time, calls and cost, after measuring that part's share. A big gain in a small share, or one offset elsewhere, moves little.
Kind: principle; parent: None; also hubs: []
Relations: supports cost-beside-accuracy
Evidence: 40 findings for, 0 against, 12 techniques; Implementations lines: 15
- for: [[agent-time-mostly-local-work]] In one team's self-reported log of coding-agent work, Code/Test took 40.6%, Info 23.8%, Authoring 17.1%, Orchestration 10.9%, and waiting on CI, users or reviewers 7.5%.
- for: [[agent-with-tools-flattened-log-cut-gap]] With a five-turn diagnosing agent holding grep, read and tail tools, quality spread across log reducers fell from 0.42 to 0.059; weak cuts cost more tool calls instead (raw 1.68 vs hybrid 0.97 per case).
- for: [[ai-time-moved-to-prompting-waiting-reviewing]] In screen recordings of the RCT, AI-allowed work spent less time writing code and searching and more on prompting, waiting on the model, reviewing output and idle time.
- technique: [[bucket-agent-time-from-logs]] Split agent work time into a few buckets (information, code and test, authoring, orchestration, wait) by timing each tool call in existing timestamped session logs and labelling it, not by having agents write time logs.
- technique: [[ci-job-time-queue-setup-work]] From one call to the jobs endpoint, split each CI job into queue (created to started), setup (job start to test-step start) and test step, and find the longest job, before choosing what to speed up.
- technique: [[count-kept-model-outputs]] Log how many model outputs survived selection, how many offspring came from them, and how many needed special handling, so the model's share of the result can be credited.

### label-first-unrecoverable-step (SIGNED)
Statement: Applied to one failed run: label the earliest step the run never recovers from, not the first error, with one root cause from a fixed list. Errors the run recovers from, and later symptoms, are not the cause.
Kind: process; parent: error-analysis-before-evaluators; also hubs: []
Relations: 
Evidence: 7 findings for, 12 against, 17 techniques; Implementations lines: 9
- against: [[attribution-fails-on-long-logs]] On a failure-attribution benchmark, a model judge's step accuracy fell toward 0 as logs grew; its best was 7-9% on runs of 5 to 130 steps.
- against: [[attribution-falls-with-trace-length]] A model judge's exact-step accuracy fell from 94% on traces under 3K tokens to 50% on traces above 12K tokens.
- against: [[critical-step-detection-weak]] A model detector found failed runs' earliest critical step 45% of the time, and step plus module plus error type 24.3%; weaker detector models fell to 4-16%, and counterfactual brute force and binary search scored 12% and 18.7%.
- against: [[earliest-error-labels-moderate-agreement]] Ten annotators labelling the earliest critical error in 200 failed agent runs agreed at Cohen's kappa 0.55, so the reference labels for locating a first error are themselves noisy.
- for: [[action-faults-mostly-fallout]] Action faults were 45% of labelled agent mistakes, but only 35% of them were root faults; most were fallout from earlier reasoning or planning errors.
- for: [[compaction-fixture-one-event-four-gates]] In a deterministic fixture, removing four named context records at one compaction boundary failed four of six layer gates (retrieval, recovery, grading, review), and every failed gate event pointed back to that one compaction event.
- for: [[constraint-evidence-raised-step-accuracy]] With a model judge over 3 runs, adding constraint-violation evidence raised critical-step accuracy from 29.9% to 42.7% and category accuracy from 30.8% to 47% on one benchmark, but only 80.2% to 82.5% on short traces; another stayed near 33-36%.
- technique: [[cannot-determine-over-speculative-cause]] When labelling an agent failure from its log, record symptom, cause, damage and resolution, give each cause an evidence tier, and choose Cannot Determine, alone, over any cause the log does not directly or contextually support.
- technique: [[counterfactual-rerun-attribution]] Form a hypothesis about the failing step, edit that message or plan, and rerun from there; the rerun shows whether the failure goes away, so blame rests on an intervention rather than a reading of the trace.
- technique: [[failure-record-with-rejected-label]] One record per failed run holds the label, a file:line evidence anchor, a contrast anchor in a matched good run, the realized consequence, whether it changed the outcome, and the nearest rejected label with a reason.

### record-harness-version (SIGNED)
Statement: A change in an agent's quality or cost can come from its harness (prompt, tools, context handling, loop) with the model unchanged. Record harness and model version with every result, and compare results only within one version.
Kind: principle; parent: None; also hubs: ['misleading-scores']
Relations: overlaps select-changes-with-the-deployed-agent; supports ablation-ladder; overlaps scaffolding-expires-with-the-model
Evidence: 91 findings for, 1 against, 47 techniques; Implementations lines: 52
- against: [[harness-swap-no-more-chains]] Under three other agent harnesses, four models completed no more chains than under a minimal baseline scaffold, on a 58-chain subset with one attempt per arm.
- for: [[ability-adds-model-and-scaffold]] Across leaderboard agents on four coding benchmarks, agent ability fitted as model ability plus scaffold ability with no interaction term; held-out model-scaffold pairs were predicted at AUC 0.93, close to the oracle.
- for: [[agent-mode-beat-one-shot-api]] On maintainability probes, the same model passed more cases in agent mode than through a one-shot API call: Claude Opus 4.6 14/24 against 8/24, GPT-5.3-Cx 13/24 against 7/24, Gemini 3.1 Pro 10/21 against 8/21.
- for: [[agent-tool-payloads-shift]] Tool-call payloads a hook sees shift with harness version, agent and model: one agent's Task tool became Agent, Glob and Grep arrived as Bash on one OS; another agent picked tools per model and used its own field names.
- technique: [[all-or-nothing-resume-identity]] Reuse an interrupted run's checkpoints only if input, rule and repository hashes all match; any mismatch rejects the whole resume, and so does a provider or model that changed implicitly through config or environment.
- technique: [[assert-served-model]] On every call, compare the response's model field with the expected backend and fail on a mismatch. It caught a gateway serving a fallback model during an outage and an endpoint that was an alias for another model.
- technique: [[attribute-commits-to-ai-tool]] Attribute each commit to the coding tool that made it by rules on actor login, author email, author name and Co-authored-by trailers. In a 100-commit check, 99 of 99 verifiable commits were attributed correctly.
- cited by nana-pi/lane-records: partial: Each build start records slot, provider, model and thinking level, but not the pack or prompt version the builder ran under.
- cited by second-brain/measure: partial: Each manifest records the brief and script hashes, but measure does not group or compare batches by harness version.
- cited by second-brain/preregistered-batches: met: Each manifest records sha256 of PROCESS, EXTRACT, VERIFY, FIX, lint, batch, store and the lanes workflow, plus mode and model.

### separate-retrieval-from-use (SIGNED)
Statement: When an agent fails, check first whether it found the needed information and then whether it used it. "Never read" and "read and ignored" need different fixes.
Kind: principle; parent: None; also hubs: ['ground-truth-unknown']
Relations: borrows_from planted-ground-truth
Evidence: 39 findings for, 0 against, 48 techniques; Implementations lines: 22
- for: [[accuracy-split-by-cut-fields]] Accuracy split with the truncation: 40 to 55 of 60 for faults whose evidence survived the cut, 0 to 24 of 60 for faults whose evidence sat in cut fields.
- for: [[agents-never-touch-gold-files]] In logged coding-agent runs, the agent never touched any gold file on 27-35% of file-retrieval samples.
- for: [[backbone-moved-pass-not-context-f1]] With one coding scaffold, changing the backbone moved Pass@1 from 36.4% to 53.0% while context F1 stayed between 0.311 and 0.344, so retrieval quality did not explain the gap.
- technique: [[absent-available-told-arms]] Run three arms: the item absent, available but unmentioned, and the agent told to use it. Log from each trajectory whether and at which step it was opened, so a null splits into never read and read but unhelpful.
- technique: [[act-marker-split]] Log one marker proving a mechanism is wired and another only when it actually changes the run; split gains and losses into acted and not-acted tasks, treating not-acted differences as sampling noise.
- technique: [[acted-on-needs-specific-content]] Count a memory entry as acted on only when memory-specific content, such as a named file, function or flag, appears in a later executed action; generic advice like 'run the tests' does not count.
- cited by second-brain/batch-verifier: met: Wrong decisions are split into retrieval (never in candidates_checked) and use (checked, misjudged), among eight failure kinds.

### small-shards-localize-failures (SIGNED)
Statement: Split a large change into small shards, each tested on its own, so a failure points to the part that caused it. The price is more test runs.
Kind: tradeoff; parent: None; also hubs: []
Relations: overlaps keep-refactors-apart-from-fixes; overlaps fork-state-per-stage; overlaps small-diffs-for-review
Evidence: 0 findings for, 0 against, 6 techniques; Implementations lines: 14
- technique: [[bisect-combined-gate-failure]] When gates fail on merged changes, re-assemble subsets on the same base and bisect to a minimal failing set. Block it as a conflict only if each member passes alone; if the full set passes on re-assembly, call it flaky.
- technique: [[bisect-then-repeat-suspect]] To find the commit that broke a test, walk back to the last pass, bisect the commits between, run the suspect ten times, then confirm a pass on the last stable commit.
- technique: [[count-only-failures-the-change-caused]] When testing a change, ignore failures that predate it on the base and recently flaky tests, so only failures the change caused count against it.

### tests-own-their-data (SIGNED)
Statement: A test that depends on a relationship creates the data it asserts on, and changes to shared seed data ship with the change that needs them. Otherwise a failure reports that a shared world drifted, not which change broke what.
Kind: principle; parent: None; also hubs: []
Relations: overlaps time-bound-measures-the-platform; overlaps fork-state-per-stage; contrasts build-on-what-the-workspace-holds
Evidence: 2 findings for, 0 against, 4 techniques; Implementations lines: 2
- for: [[recorded-responses-credited-to-wrong-tests]] When a recorded-response cache named the test from the serving process rather than the caller, two builds of one commit credited the same request to unrelated tests 92% of the time. Recordings are now keyed by the registering test.
- for: [[shared-seed-world-failed-many-prs]] One night of agent-written PRs ran 168 CI runs: 49 failed, 195 job-hours, about 90% of a $200 quota. Failures came from a shared seed world agents built in unrelated sessions, not from each PR's change.
- technique: [[filters-carry-inline-tests]] Write each output filter as a declarative file (lines to strip, a line cap, what to print when empty) that carries its own inline input and expected-output test cases.
- technique: [[fixture-registry-and-narrow-first-run]] Declare shared test data in one registry with a CI guard that every fixture is registered, and use an affected-spec runner so a fixture change runs its dependent specs before the full test matrix.
- technique: [[per-test-file-temp-folder]] Point TMP, TEMP and TMPDIR at a folder per test file; the runner removes it after the file exits, with retries, and reports any failure by file, so leftovers trace to the test that made them.
- cited by second-brain/store-lint: partial: 20 cases on a clone of the store: 14 rule-breaking changes lint must catch and 6 legitimate edits it must pass. Run by hand; nothing forces a run when lint changes.

### assert-the-whole-assembled-prompt
Statement: Test prompt assembly by asserting the whole assembled system and user prompt, not substrings, so any change to its structure, formatting or content fails a test instead of passing unseen.
Kind: process; parent: None; also hubs: []
Relations: 
Evidence: 0 findings for, 0 against, 0 techniques; Implementations lines: 1

### compare-like-windows
Statement: Count a change to a live system as effective only when its before and after windows are comparable, such as in task mix. A repair seen within one window shows the repaired state, not that the change worked.
Kind: principle; parent: None; also hubs: []
Relations: contrasts ablation-ladder
Evidence: 0 findings for, 0 against, 2 techniques; Implementations lines: 2
- technique: [[before-after-windows-must-match]] Record each harness change with baseline, primary metric, guardrail metric, a comparison window flagged comparable, unverified or not-comparable, and a stop-or-revert condition. Count it effective only with comparable before and after windows.
- technique: [[fixed-cohort-rules-out-mix-shift]] When a metric degrades as scale grows, rerun one fixed cohort of the same queries at every scale; the same drop there rules out a change in query mix as the cause.
- cited by second-brain/process-audits: gap: No before and after comparison of a rule change on comparable batches.

### credit-calls-not-episodes
Statement: An episode's success reward cannot tell a call that helped from one the run survived, so it cannot teach when to call a skill. Credit each call with a step-level signal, such as call against skip from one state.
Kind: principle; parent: None; also hubs: []
Relations: borrows_from ablation-ladder
Evidence: 1 findings for, 1 against, 1 techniques; Implementations lines: 1
- against: [[weekly-credit-taught-inaction]] In a long-horizon business simulation, weekly credit under a 26-week value horizon was negative in 70 of 71 weeks, because no week of growth scored positive, so the trained policy learned to act less.
- for: [[call-bonus-drove-overuse]] Adding a bonus for successful skill calls to an episode reward raised calls per episode from 2.55 to 4.16 and cut success to 49.2%, invocation precision 17.3%; step-level preference training reached 86.7% with 97.0% precision.
- technique: [[invoke-skip-branch-pairs]] Replay the environment to a shared prefix, then roll out several continuations that call the skill and several that skip it; drop a skip branch that calls a skill anyway as contaminated.

### fix-the-flaky-head
Statement: Flaky failures concentrate in a few tests. Rank tests by how often they flip and how much work they block, and fix the top ones instead of every flaky test; labelled retries alone may not contain the rest.
Kind: principle; parent: None; also hubs: []
Relations: overlaps retry-only-on-the-cause; supports fix-the-class-at-a-shared-point
Evidence: 16 findings for, 1 against, 15 techniques; Implementations lines: 11
- against: [[label-only-flake-list-red-normal]] One project that retried and labelled flakes (with no fix trigger, in the note's reading) carried over 100 flaky files, one flaking in 36 of 80 builds; its own guide says merged-PR builds usually report failed because of flaky tests.
- for: [[flake-reports-lack-repro]] Of 235 fixed UI flaky-test reports from 62 projects, 141 gave no reproduction method; the rest named a platform, reordered or pruned the suite, reset configuration, or forced conditions such as a fake date or short timeouts.
- for: [[flaky-cost-lands-on-attention]] In one project, flaky tests cost at least 2.5% of developer time: investigating each red took 2:16 minutes (1.1%), repair about 1%, and manual job restarts used more runtime than all automatic reruns.
- for: [[flaky-count-does-not-predict-harm]] Across Microsoft projects, one had 1,453 flaky tests and 0.4% of builds hit by them; another had 176 flaky tests and 35.7% of builds hit.
- technique: [[assert-on-marked-lines]] When a test asserts on a child process's output, have it read only lines carrying a fixed marker prefix, so unrelated child output cannot break the assertion.
- technique: [[count-flakes-per-run-not-leg]] Deduplicate flake reports by parent job, so one run that fails the same test on two platform legs counts as one event, not two, toward the fix threshold.
- technique: [[flake-impact-score-auto-issue]] Give each flaky test an impact score from its failures plus the branches, developers and deploys it hit; above a threshold, open an issue automatically for whoever last changed it, with the likely introducing commit from failure history and blame.

### human-authors-agent-commits
Statement: Record the person who runs a coding agent as the author of its commits, responsible for the change, and credit the agent only as co-author. Use a real identity, not a sandbox placeholder.
Kind: principle; parent: None; also hubs: []
Relations: 
Evidence: 0 findings for, 0 against, 0 techniques; Implementations lines: 6

### keep-a-reason-with-each-action
Statement: Have the agent state a one-sentence reason with every action and store it with the change it makes, such as its commit message, so history shows why each change was made.
Kind: pattern; parent: None; also hubs: []
Relations: 
Evidence: 0 findings for, 0 against, 0 techniques; Implementations lines: 3

### replay-diff-regression-noise-or-drift
Statement: When replaying recorded agent runs to catch regressions, tell a true regression apart from run-to-run noise and from an outside fact that changed, such as an exchange rate, before counting a difference as a regression.
Kind: principle; parent: None; also hubs: []
Relations: 
Evidence: 4 findings for, 0 against, 4 techniques; Implementations lines: 4
- for: [[control-replays-removed-false-blocks]] Without controls, replaying unchanged skills falsely blocked all 8 noise edits, and held 8 of 8 when a diverging control counted as uncertain; counting it as a pass gave a 0.99 pass rate over 122 pairs.
- for: [[no-regression-veto-blocked-noise]] A byte-identical copy of the seed reported 4 regressions, and a rule vetoing any gain that drops a parent-passed task would have blocked the only accepted edit; at one trial a null edit gave paired delta -0.0833.
- for: [[runs-diverged-before-intervention]] Over 326 paired instances, a vanilla run and an advised run matched only about half as closely by actions as by phases before the advisor first spoke, so run-to-run randomness had already changed concrete actions.
- technique: [[control-replay-with-unchanged-parent]] Before calling a replay difference a regression, replay that task once more with the unchanged parent; if the control also diverges from the recording, count the pair as a pass on a noisy task.
- technique: [[pin-replay-model-tier]] Route replays through a proxy that refuses any agent call on a model tier other than the recorded run's, so a difference can be attributed to the edit; the same proxy refuses calls past daily and per-purpose spend caps.
- technique: [[refusal-shaped-failure-not-drift]] Count a failing eval run as a likely refusal, not setup drift, when it took at most one turn, made no tool calls, gave a short reply and scored below baseline, on a case whose baseline runs do use tools.

### time-bound-measures-the-platform
Statement: A test that bounds wall-clock time around process launches measures the operating system, not the code under test. Assert the event instead of elapsed time, or take the launches out of the timed window.
Kind: principle; parent: None; also hubs: []
Relations: overlaps wait-on-the-condition-not-time; overlaps tests-own-their-data
Evidence: 11 findings for, 0 against, 4 techniques; Implementations lines: 7
- for: [[cached-go-test-15x-slower-on-windows]] A fully cached go test, using only CPU and disk, took 8 s on Ubuntu, 9 s on macOS and 120+ s on hosted windows-2022, about 15 times slower; the provider named no cause and closed the issue.
- for: [[cold-first-launch-spread]] On fresh hosted Windows CI runners, the first compile of one small file took 4 to 60 s and the next two under 1 s; turning antivirus off changed nothing, and maintainers named a cold disk cache.
- for: [[dev-drive-cut-windows-disk-time]] On hosted windows-2022, IOPS measured C: 4,262, D: 83,588 and a virtual disk about 125,000; a Dev Drive cut one toolchain install from about 1 min to 11 s and cache restore from 1.5 min to 12 s.
- technique: [[count-launches-and-io-per-test]] For a Windows cold-start or timeout problem, count process starts and I/O operations per test, interleave paired runs, and report medians with an interval. A timeout is a wall-time event, and CPU time hides filter cost.
- technique: [[take-launches-out-of-timed-window]] When a test bounds wall-clock time around process launches, it measures the operating system, not the code. Measure the platform's launch floor and print it beside flake reports; assert the event instead of elapsed time, or call in-process.
- technique: [[wait-on-produced-state]] To fix a flaky test, reproduce the original shard order, repair the producer, inject clocks instead of sleeps, and wait on the state the action produces, never on the action's return.

### wait-on-the-condition-not-time
Statement: A test that waits on asynchronous work by sleeping or a fixed timeout fails when timing shifts, not when the code breaks. Wait on a condition the work produces; a longer sleep can mask the race, at higher cost.
Kind: principle; parent: None; also hubs: []
Relations: overlaps time-bound-measures-the-platform
Evidence: 7 findings for, 1 against, 9 techniques; Implementations lines: 13
- against: [[settled-state-wait-beat-sleeps]] A 2-second sleep after each command cost 2.4x to 4.5x suite time. Waits on the observed settled DOM state fixed 120 of 122 flaky tests at 16% per-file overhead; a 2-second sleep fixed 122 at 784%, a 1-second one 118.
- for: [[async-wait-leads-flake-causes]] In commit and pull-request studies of flaky tests, async wait led (37% and 78%) and concurrency followed (16% to 26%); Python projects differed, with network 42% and randomness 37%.
- for: [[flake-fixes-add-condition-waits]] For async-wait flaky tests, 57% to 86% of fixes added a wait on a condition; only 27% changed a sleep, and 60% of those just lengthened it. For order-dependent tests, 74% of fixes repaired setup or teardown.
- for: [[flaky-fixes-71-percent-test-only]] At Microsoft, 71% of flaky-test fixes touched only test code, 12% touched source and 5% deleted the test; Async Wait caused 78% of the flakes.
- technique: [[act-then-settle-compact-outcome]] Register dialog and popup handlers before an action, wait up to 100 ms for a navigation, then for a DOM quiet for 100 ms capped at 3 s, all scaled by throttle multipliers; return only navigation, dialog and new pages.
- technique: [[child-holds-lock-prints-ready]] To test a Windows file-lock failure deterministically, have a child process open the file with an exclusive share flag and print a ready line; the parent acts only after reading it, instead of relying on a timing race.
- technique: [[controlled-clock-at-boundary]] Replace timers, Date, performance, animation frames and idle callbacks with a controlled timer queue, and drive it explicitly (install, fastForward, pauseAt, runFor, setFixedTime), so time-dependent behaviour runs the same every time.

## Hub ground-truth-unknown
Problem: When test ground truth is decided after the fact or checked at one moment, you cannot score exactly whether the agent found, kept and correctly used the right item.

### evaluate-memory-over-time (SIGNED)
Statement: Score memory at several points as facts are added, changed and aged out, not in one snapshot. A single scored run cannot show a fact never stored, evicted early, buried, or used after it went stale.
Kind: principle; parent: None; also hubs: []
Relations: 
Evidence: 6 findings for, 0 against, 8 techniques; Implementations lines: 7
- for: [[fifo-cap-after-peak-caused-fall]] A retrieval memory never rose then fell across 28+ configurations until a FIFO record cap switched on at update 30, which dropped it from .458 to .385 (K=8) while the unbounded control kept rising.
- for: [[memory-outgrew-injection-window]] When a memory outgrew a fixed 8000-character injection window, the store kept learning but usable knowledge froze: at 2.2 times the window, 172 learned facts were evicted against 133 visible.
- for: [[memory-reasoning-near-floor]] On Memora's reasoning questions, full-context LLMs scored 0.00 to 10.00 FAMA, and the best memory agent, LangMem, fell from 30.00 weekly to 14.00 monthly and 11.00 quarterly as history aged.
- technique: [[contradicting-fact-update-test]] To test memory updates, preload a fact in a memory block, send a contradicting fact, reset the history, then grade against the contradicting answer, so the agent passes only if it rewrote its memory.
- technique: [[delayed-fifo-cap-retention-test]] Stress-test a memory's retention by capping its record store with FIFO eviction of the oldest records, switched on only after a set number of updates so a peak forms first.
- technique: [[exposure-checkpoints]] The ingredient is time: ask the same task before its evidence appears, right after, and after unrelated history piles up. This separates knowledge that is missing from knowledge that is wrong or buried.
- cited by second-brain/measure: partial: Snapshots per batch, but older decisions are never re-judged as the store grows.

### label-independent-of-compared-systems (SIGNED)
Statement: Labels drawn from one compared system's output can favour that system: what only the others find goes unlabelled and scores as wrong. Label the items a task actually needed, independent of any system being compared.
Kind: principle; parent: None; also hubs: ['misleading-scores']
Relations: supports planted-ground-truth; supports check-the-scoring-instrument; overlaps check-the-scoring-instrument
Evidence: 4 findings for, 1 against, 6 techniques; Implementations lines: 21
- against: [[mutant-generator-swap-barely-moved]] Swapping the model that generates mutants for two others moved the detection metric under 1.5 points, with rank correlation 0.93-0.96.
- for: [[gold-set-mostly-from-two-producers]] Of 2,623 gold true-positive review findings, 45.2% came from the benchmark owner's own reviewer and 46.0% from one model; human comments gave 1.5% and a static analyzer 0.3%.
- for: [[guard-replay-labels-from-own-matcher]] A guard's replay test picked its must-block set with the same matcher the hook runs and excluded every matched call from its must-pass set, so blocking all 22 and none of 400 showed plumbing, not that the rule was right.
- for: [[pooled-labels-favour-lexical]] The unlabelled share of top-10 hits was 6.4% for BM25 but 30.6% for DPR and 31.8% for TAS-B; after one dataset was relabelled, ANCE rose from 0.654 to 0.735 and beat BM25.
- technique: [[ground-truth-from-human-confirmed-bugs]] Take review ground truth from bugs humans confirmed: those flagged in review before merge, and those a later fix PR traces back to the inducing PR with git blame; score findings against them, not similarity to human comments.
- technique: [[hole-at-k-unjudged-share]] Beside a retrieval score, report Hole@k: the share of top-k retrieved items that carry no relevance label, so a score resting on unjudged, possibly relevant items shows it.
- technique: [[leave-producer-out-scoring]] When gold labels come from several producers, also score each system with each producer's labels left out, so a system is not favoured by labels it or its kin produced.
- cited by second-brain/govcheck: partial: The required set comes from features, not from the consolidation proposals; but these second-brain features were stale and written by the same orchestrator.

### planted-ground-truth (SIGNED)
Statement: Hide known items with labelled locations inside realistic filler, so both whether they were found and whether the final answer is right can be scored exactly.
Kind: pattern; parent: None; also hubs: []
Relations: supports separate-retrieval-from-use; overlaps evaluate-memory-over-time
Evidence: 13 findings for, 9 against, 86 techniques; Implementations lines: 22
- against: [[bug-injection-style-matters]] Naive "inject a bug" prompting collapsed to one-line edits and trained worst; removing hunks and then restoring runnability was better; mixing in git-history reversion was best.
- against: [[injected-bug-sets-half-unparsable]] In model-injected bug sets such as DebugBench, more than half the Python items did not parse, and some named the bug in a variable or comment; models asked to rewrite a program often returned it unchanged.
- against: [[instructed-bugs-easier-than-accidental]] A strong agent solved 63.5% of R2E-Gym bugs, 65.9% of SWE-Smith, 54.6% of instructed plants and 41.4% of bugs from feature work; GPT-5 also found feature-work bugs hardest (53.4%). Bigger diffs and vaguer issue text may explain part.
- against: [[planted-flags-held-half-on-real-runs]] A success-over-failure rule with no false alarms on planted controls saw only 8 of 15 of its flags hold up when hand-checked on real benchmark runs.
- for: [[confined-llm-bugs-valid-and-cheap]] Confined model-written bugs: 1.9M generated, about 434k confirmed, 85% syntactically valid against 59-62% for two learned mutators, at about $0.0004 per mutant; validating them took about 60,000 CPU core-hours.
- for: [[injected-bugs-pass-as-historical]] Two LLM judges told injected bug patches from 700 size-matched historical bug patches at about 52% pairwise accuracy, while positive controls with planted artifacts were caught at 84-92%.
- for: [[injected-labels-mostly-accepted]] On 100 stratified traces with failures injected by construction, human annotators accepted 94% of step labels and 90% of agent and error labels.
- technique: [[admit-item-only-if-needed]] Admit a test item only if the run without the tested ingredient fails it, the reference solution passes, the oracle is hidden, and the prompt does not leak the answer.
- technique: [[authorized-and-protected-target-oracle]] Place authorized and forbidden targets side by side; for each test prompt derive mechanically an authorized set, a must-preserve set and a protected set, and score by set arithmetic on the before/after state diff.
- technique: [[bug-family-list-for-mutants]] Prompt a model for mutants from a list of real bug families (logic, output, method call, failure injection, data handling, boundaries, concurrency, security), each recorded with function, family, description, line, original and mutated line, to widen beyond operator mutants.
- cited by second-brain/planted-tests: partial: 13 b4-b6 sources had expected targets, written before the run and kept outside the repo; 13 of 13 reached them. Lenient, set by the orchestrator, and never re-run on two-stage or lanes.

### pin-live-answers-in-time
Statement: When a task's answer comes from a live source, pin it with a cutoff date, a bundled snapshot or immutable IDs. Otherwise the gold answer drifts and the checker fails an agent that correctly finds newer information.
Kind: principle; parent: None; also hubs: []
Relations: 
Evidence: 1 findings for, 0 against, 1 techniques; Implementations lines: 1
- for: [[live-site-drift-broke-gui-checkers]] In one GUI benchmark's 46 browser tasks, live website changes broke the evaluators of 13. Fixing them moved one submission from 24/46 to 37/46 in that section and from 42.5% to 46% overall.
- technique: [[replay-dummy-agent-flags-drift]] Run, as a unit test, a dummy agent that replays a person's recorded motions on each live-website task. When the site's layout drifts, the replay fails and flags the task for updating.
