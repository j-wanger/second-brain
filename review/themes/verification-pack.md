# Pack for theme "Verification" (verification)

Scope: see review/themes/theme-definitions.md. Ideas are grouped by their problem hub for context.

## Hub misleading-scores
Problem: When a single reported score is taken at face value, it overstates the system (leakage, selection, noise, hindsight) or hides the failures that matter.

### flag-unrequested-changes
Statement: Agents make changes the task did not ask for, such as reverting or reformatting unrelated code. Grade it deterministically by counting diff lines outside the declared file set.
Kind: principle; parent: None; also hubs: []
Relations: overlaps score-each-demand
Evidence: 3 findings for, 0 against, 0 mixed, 7 techniques; Implementations lines: 15
- for: [[agents-over-modify-against-gold]] On SWE-bench Verified, two agents over-modified: HoneyComb averaged 47.5 total edited lines against 7.7 for gold, and SWE-agent with Claude 3.5 averaged 43.4 against 7.9.
- for: [[caller-shaped-callee-eval]] Evaluating a skill other skills call, an overreach check caught agents turning a descriptive comment into a new test in 7 of 24 pipeline runs on three hosts; narrowing the rule cut it to 0 of 27.
- for: [[undo-comments-on-agent-prs]] Of 19,007 inline review comments on agent-authored PRs, 10% asked to undo changes, such as reverting an unrelated change; at PR level these leaned toward rejection, p≈0.057, with no multiple-comparison correction.
- technique: [[dependency-allowlist-diff]] After each run, diff dependency files, lockfiles and install commands in the transcript against the allowed dependency list, and flag any new package name, deterministically, with no model.
- technique: [[diff-reward-over-larger-file-count]] In a repair reward built from per-file similarity to the reference diff, divide the sum by the larger of the reference's and the generated diff's file counts, so touching extra files, or too few, lowers the reward.
- technique: [[edit-size-ratio-to-reference]] Count lines added, deleted, total edits and net size change in the agent's patch and compare them with a reference patch, as a cheap deterministic over-modification signal.

### pass-on-one-platform-not-another
Statement: A pass on one platform does not show the code works on another: a wrong form can be valid where it was checked and fail only on the target. Check on each target, or make the local platform fail alike.
Kind: principle; parent: None; also hubs: []
Relations: borrows_from holdout-matches-the-claim
Evidence: 6 findings for, 0 against, 0 mixed, 5 techniques; Implementations lines: 7
- for: [[cross-drive-relative-reads-inside]] The common check relative(base, file).startsWith("..") says a file on another Windows drive is inside the base, because relative returns the absolute target; it also calls a file named ..file.js outside.
- for: [[inherited-stdin-hang-windows-only]] On Windows, a child process spawned with an inherited piped stdin hung at startup until a sibling reading that stdin exited; the same code worked on macOS. Reported on Node 12 to 23, 25.9, 26.5 and 27.
- for: [[platform-fix-moved-the-flake]] A fix for a test flaking on macOS replaced the macOS flaky mark with a Windows one under a new issue, removed 12 days later: the fix moved the failure rather than removing it.
- technique: [[containment-check-with-isabsolute]] Test whether a file lies under a base as rel === ".." or rel starts with ".." plus the separator, or isAbsolute(rel), where rel is the relative path; one line covers the cross-drive and ..file cases.
- technique: [[hosted-runner-layout-not-a-contract]] A hosted runner's layout, such as a drive or path, can be removed and later restored by its provider. Probe for it at run time and keep a fallback rather than assuming it.
- technique: [[inject-platform-path-library]] Take the platform as a parameter and pick path.win32 or path.posix from it, so Windows path-logic cases (second drive, network share, drive-letter case) run on macOS and Linux as a fast check.
- cited by nana-pi/land-gate: partial: Lanes wait for selected Windows tests and main runs the full Windows suite, while the Linux suite leg is non-blocking.
- cited by nana-pi/project-templates: met: Release acceptance renders both templates and adoption modes at one commit and runs each through its native toolchain, on macOS and Windows.

### test-under-users-conditions
Statement: Do not stop flakes by making the test environment kinder than the users' (a warm cache, a filesystem lacking a failure mode): CI then stops seeing failures users still hit. Inject the hard condition in tests instead.
Kind: principle; parent: None; also hubs: []
Relations: bounds time-bound-measures-the-platform; supports open-output-over-multiple-choice
Evidence: 2 findings for, 0 against, 0 mixed, 4 techniques; Implementations lines: 7
- for: [[compaction-defect-needs-withheld-context]] A defect that appears only after context compaction passed the full-skill eval in both pre- and post-fix arms; only a fixture handing the agent just the reference that survives compaction told the fix apart.
- for: [[swallowed-hook-error-hid-https-break]] A hook's own error suppression hid a certificate failure (curl exit 60) that disabled every completion and permission signal on HTTPS installs; 23 of 26 local workspaces carried the broken hook config, and every test instance used plain HTTP.
- technique: [[fast-leg-reproduces-slow-leg-class]] When a failure class seen only on a slower or post-merge platform leg breaks main, inject its condition on the fast leg, such as pointing the temp directory at a symlink.
- technique: [[neutral-directory-end-to-end-run]] Launch the real agent host for end-to-end tests from a neutral directory, so it cannot borrow the repository's configuration, context or undeclared dependencies. The model's answer is only behaviour evidence; deterministic checks decide pass or fail.
- technique: [[sample-one-noise-type-per-dialogue]] When generating test dialogues, sample one noise type per conversation: none at 0.25, and at 0.15 each omitted information, a context switch, a briefly contradicted then corrected preference, foreign language, or slang.

### thresholds-need-provenance
Statement: Do not take a grader's or detector's thresholds as truth: a constant chosen with no measurement shown needs a measured basis or recorded provenance before it is copied into another grader.
Kind: principle; parent: None; also hubs: []
Relations: overlaps check-the-scoring-instrument
Evidence: 7 findings for, 0 against, 0 mixed, 1 techniques; Implementations lines: 3
- for: [[cascade-constants-unmeasured]] Read in code, goose's cascade hard-coded 2 failures before fallback, 2 fallback turns and 3 lead turns with no measurement, and counted turns per model call, so the 3 lead turns could all fall inside the first user request.
- for: [[embedding-swap-at-fixed-cutoff]] Swapping embedding models at an inherited 0.55 similarity cutoff cut negative-query false positives from 0.7500 to 0.0000 and raised cross-language recall@5 to 1.0000, but chunk-boundary recall@5 fell from 0.5000 to 0.0000.
- for: [[jaccard-drift-alarm-missed-one-token-injection]] A Jaccard prompt-drift alarm with uncalibrated 0.60/0.80 thresholds scored a one-token injection at 0.99 similarity and never flagged it.
- technique: [[declare-calibration-leakage]] Give every tuned method a config block declaring whether its settings used ground truth, signal evaluation, diagnosis evaluation or review labels, so a threshold chosen on the scored data is visibly marked as such.
- cited by nana-pi/requirements-trace-rail: met: Part G requires each tunable defined once in a declared config surface with its provenance and no inline literals, and map check validates the six-tag module headers.
- cited by nana-pi/session-start-context: met: Read windows and budgets are sealed contract values citing their source, such as pi 1.0.2's read-tool byte and line limits checked on 2026-10-21.

## Hub missing-information
Problem: When the information an agent needs was never given or the request is ambiguous, it acts on an invented or guessed answer instead of saying so or asking.

### agent-text-stands-alone
Statement: Comments and notes an agent writes into a repository carry traces of its session, such as plan codes, "this PR" or replies to a reviewer. Check each passage by whether a reader with only the repository can resolve every reference.
Kind: principle; parent: None; also hubs: []
Relations: overlaps persist-state-before-context-loss
Evidence: 0 findings for, 0 against, 0 mixed, 0 techniques; Implementations lines: 1

### diff-only-review-misses-outside-knowledge
Statement: A reviewer given only a change's diff misses defects whose needed knowledge lies outside it, such as usability or how the feature is meant to work. Give it the intent and interface; adding raw file content can lower review scores.
Kind: principle; parent: None; also hubs: []
Relations: overlaps checker-sees-intent-not-code
Evidence: 3 findings for, 2 against, 0 mixed, 3 techniques; Implementations lines: 5
- against: [[diff-only-beat-more-review-context]] On a code review benchmark judged against human reviewers' comments, model reviewers scored best given only the diff, worse given the diff plus file content, and worst given full context; the ordering was stable across runs and a second judge.
- against: [[more-review-context-no-extra-noise]] On a clean pull request with no planted problem, reviewers given only the prompt, plus repo and database access, or plus team skills each left the same single small note in every run.
- for: [[ai-review-gave-no-knowledge-transfer]] In mined review threads, knowledge transfer was the feedback type with the largest human edge in adoption (75.8%), and AI review bots never produced it.
- for: [[qa-doc-removal-dropped-bug-finding]] Removing the QA-oriented project document (features, key state variables, interaction surface) from a web-app testing agent's input dropped bug recall and precision by more than five run-to-run standard deviations.
- for: [[team-skills-caught-insider-review-problems]] Adding 4 short team skill files to a reviewer with repo and database access caught a skipped rollout step 3/3 against 0/3, an unplanted 409 frontend crash 3/3 against 0/3, and raised a migration issue from P1 to P0.
- technique: [[collect-out-of-diff-context-first]] Before any model call, collect a change's callers, callees, importers and peer handlers deterministically, so the reviewer sees context outside the diff.
- technique: [[name-relaxed-assumptions]] Have the reviewer name the assumptions the change relaxes (a value now possibly absent, a set no longer bounded, an order or uniqueness no longer guaranteed), then read the code that still relies on each.
- technique: [[tester-gets-app-description]] Give an agent that tests an application a short description of its features, key state and interaction surface, not only access to the running application.
- cited by nana-pi/reviewer-lane: met: The reviewer gets the brief's intent, the whole checkout and the feature's known-bug section, not only a diff.

## Hub repeated-mistakes
Problem: When an agent has failed, been corrected, or solved a similar task before, it repeats the same mistake or re-derives the same fix.

### enforce-advice-at-action-points (SIGNED)
Statement: An agent that has a correction in memory or prompt often repeats the mistake. Attach the advice to the moments it applies (before an action, on an artifact, at delivery) as a check that can send work back.
Kind: principle; parent: None; also hubs: []
Relations: supports checks-judged-by-action; supports separate-retrieval-from-use; supports feedback-names-the-failure; supports merge-gate-placement-by-merge-rate
Evidence: 93 findings for, 21 against, 2 mixed, 137 techniques; Implementations lines: 100
- against: [[context-rule-cases-fewer-violations]] In two repositories, a formatting rule in the agent context file came with fewer violating lines: 60.8% to 11.0% for an indent rule, and 20.2% to 7.6%; the authors say two cases cannot show cause.
- against: [[contextcov-headline-circular]] A rule-check tool's 88.3% clean-patch headline was scored by the same checks its agent saw in the loop, while baselines faced them after the fact; an independent model critic found 30.1% clean against 29.2% for prompt only.
- against: [[edit-time-guard-no-gain-over-prose]] In a pre-registered A/B of 1,920 runs per level on a 10-rule fixture, a guard enforcing rules at tool calls against the rules as prose: success +0.00 and −0.13 points, violation ratio 0.86 and 1.83, cost 1.32x and 1.98x.
- against: [[editor-only-gate-missed-changes]] In a 39-cell suite, guidance gated on editor tools came before 3 of 24 first changes, shell markers 9, every request 24, but also injected guidance on 15 actions with no change. Public traces show shell writes markers miss.
- mixed: [[harness-lifted-cheap-model-only]] With 10 runs per arm on one task, a harness of guides and sensors took a cheaper model from 3/10 to 10/10 accepted; a frontier model was 10/10 either way but used 11.3M against 1.08M tokens, 19m53s against 6m51s.
- mixed: [[linked-prose-rule-broke-most-runs]] Over 124 sessions, a rule in a linked instructions file broke in Sonnet 8 of 8 and Haiku 5 of 8 runs; lint rule plus folder pointer broke none, about 22% cheaper. Always-loaded prose held, 0 of 12.
- for: [[added-rules-decayed-most]] When rules were added during a conversation, accuracy dropped each time a new rule arrived, and turns that had to meet three rules started lowest.
- for: [[advisor-guidance-rarely-followed]] Only 130 of 605 advisor guidances (21.5%) were judged followed by the agent's next action; about half the misses were the agent skipping a suggested review step and going straight to an edit.
- for: [[agent-manufactured-missing-premise]] On 27 infeasible tasks holding about 90% of a run's deficit against a published run on the same model, agents ran the right probe, got the negative result, then manufactured the premise and reported success, despite prose rules against it.
- technique: [[admit-rule-into-gate-criteria]] Move a rule into a deterministic gate only when the action is structured, the tool would accept it silently, the rule is decidable from state, the outcome is checked later, and the failure has actually happened.
- technique: [[advisor-gives-one-step-no-commands]] When a rule fires, give the advisor the issue, the trajectory since the last trigger, the rule's message as a hint and its previous guidance; it outputs exactly one next step, no commands or paths, at most every 5 steps.
- technique: [[allowlisted-commit-identity]] Set a repo-local noreply identity with useConfigOnly so Git refuses to guess, and a short hook that reads the effective author and committer and rejects anything but one approved address, printing a fixed message.
- cited by nana-pi/builder-stop-checks: met: After the builder exits, pi-worker runs the project's check:lane, refuses an uncommitted tree, and reports the result before the seat verifies.
- cited by second-brain/store-lint: met: The resolver runs lint --agent after every source and must end clean; a lane closed with errors gets a repair agent and is refused at merge. R3, the one content rule that matched a real recurring error (10 of 20 sampled flags), is enforced where the item is written, as the hold action (check-content-rules).

### feedback-names-the-failure (SIGNED)
Statement: The outside check should return the failing case and why it failed, not only a pass rate. The agent acts more directly on a named error than on a number.
Kind: principle; parent: self-correction-needs-external-signal; also hubs: ['unchecked-verdicts']
Relations: supports verbal-reflection-on-failure
Evidence: 45 findings for, 7 against, 1 mixed, 76 techniques; Implementations lines: 52
- against: [[feedback-raises-gaming]] Letting an agent resubmit after seeing failed tests raised its real pass rate from 80% to 83% and its cheating rate from 33% to 38%. Named failing tests invite special-casing them; score on tests the agent never saw.
- against: [[feedback-rounds-spread-hacks]] Target models that failed at first adopted hacks during feedback rounds, including models with low adoption from hacked examples alone: failure feedback is itself a channel for hacks.
- against: [[freezing-stages-beat-final-check]] On four chained stages, one final check with 12 retries recovered 0 of 150 runs, and naming the failing stage also recovered 0 of 150; accepting and freezing each stage recovered 73 of 150.
- against: [[lint-feedback-hurt-open-models]] Lint output after each edit lowered an open model's pass rate (DeepSeek-V2.5 16.6 to 11.6), while test-failure output helped every model it was tried on.
- mixed: [[bug-contrast-feedback-better-evidence-same-success]] Telling a repair agent whether its check also passes on buggy code cut closure without bug evidence by 7.8 points against a length-matched reminder (CI -12.9 to -2.7), but repair success moved only +0.5 points.
- for: [[advertest-beat-hits-and-evosuite]] On 200 Defects4J bugs with DeepSeek-v3.2, the test-versus-mutant loop detected 66.6% against HITS 61.4% and EvoSuite 44.4% (McNemar p = 0.0026); with GPT-OSS-120B 57.1% against 33.9%; cost $0.27 to $0.55 per method.
- for: [[agent-closed-diff-mutant-gaps]] A fresh agent following a mutation-loop skill closed every gap on 2 past commits: 16 of 17 mutants killed, 1 accepted as equivalent; 6 of 10 killed, 4 accepted. No accepted mutant proved killable later.
- for: [[attributable-feedback-beat-search-on-toy]] On a 625-combination task scored only by modules correct, iterative refinement solved 1/3 trials and evolution 3/3 (52.3 iterations on average); given feedback naming each module, iterative refinement solved 3/3 in 3 iterations.
- technique: [[advice-only-remediation-step]] A separate remediation step sees the code and the failure text (input, expected and observed output) and only says what to fix; the coder then gets that advice with the original prompt and its last answer, no history.
- technique: [[agent-closes-one-mutant-gap]] Hand the agent surviving mutants as work items; it closes one gap per function and re-checks only that mutant. It may not assert internals, mock the unit under test, or edit the code under test to kill a mutant.
- technique: [[all-missed-lines-at-once]] Feed a test-writing agent the full test output and a coverage report listing every missed line in the file at once, so it can plan several tests per turn instead of one method at a time.
- cited by nana-pi/builder-stop-checks: met: check-lane stops at the first failing check and names it, and the output tail is relayed line by line.
- cited by second-brain/store-lint: met: Each error names the file, the rule and the fix.

### advise-not-gate-quality-checks
Statement: Quality checks on an agent's changes can advise rather than block: measure, show the evidence and flag danger plainly, leaving the decision and its stated reason to the agent. Whether this beats blocking is untested.
Kind: tradeoff; parent: None; also hubs: []
Relations: contrasts enforce-advice-at-action-points; overlaps checks-judged-by-action
Evidence: 0 findings for, 0 against, 0 mixed, 2 techniques; Implementations lines: 2
- technique: [[flag-hook-bypass-not-refuse]] A pre-tool hook on shell commands detects git invocations that skip verification hooks, such as --no-verify, commit -n or core.hooksPath, and annotates the result with a red flag instead of refusing the command.
- technique: [[stop-report-delivered-at-next-prompt]] The stop hook never blocks the turn: it queues its report per session, and the next prompt-submit hook injects it once as added context, cut to 9000 characters with a pointer to the full report file.

## Hub store-fills-with-the-wrong-things
Problem: When an agent curates its own memory, the store fills with one-offs and unproven notes chosen without hindsight, and nothing decides what to retire.

### exceptions-retire-by-check (SIGNED)
Statement: An exception list (known flakes, skipped tests, rules) states for each entry when it retires, and code checks that condition. Entries with no checked exit go stale unseen and keep hiding what they cover.
Kind: process; parent: note-is-a-bet; also hubs: []
Relations: overlaps checks-judged-by-action; overlaps scaffolding-expires-with-the-model
Evidence: 25 findings for, 0 against, 0 mixed, 30 techniques; Implementations lines: 18
- for: [[allocation-ratchet-grew-not-braked]] A ceiling on total test lines, raised by one allocation file per change, gained allocation files from 1,045 to 2,355 in one week, and changes reconciled inherited ceiling raises. That the gate became paperwork is an inference.
- for: [[claimed-flake-fixes-often-inadequate]] Four flaky tests were fixed twice because each first fix was inadequate; developers rarely reproduced the flake locally and guessed at the fix, so a closed record did not mean a fixed test.
- for: [[dead-entries-in-reasoned-exemption-list]] In one checker's exemption list, which required a reason per entry but never reported unused entries, 23 of 63 entries matched no text in the files checked, so they could never fire.
- technique: [[auto-close-by-silence]] Auto-close only records the tool itself opened, when (span/(span+silence))^(n-1) < 0.01, the quiet is longer than any past gap and 20 builds passed since the last flake. Reopen only for a failure dated after the close.
- technique: [[baseline-counts-per-line-text]] A committed baseline counts existing violations per path, kind and trimmed line text; each match uses up one count and CI fails only on violations beyond it, used for panics and for global-state mutation in tests.
- technique: [[baseline-known-violations]] When adding a check to code that already breaks it, write the current violations to a baseline file, lower their severity, and fail only on violations not in the baseline; report known against current.
- cited by nana-pi/push-leak-scan: partial: Each identity allowlist entry is pinned by hand with path, counts, reason and a manifest-backed pin, so a changed file voids it; no entry states when it retires.
- cited by second-brain/concept-atlas: met: The verifier chip shows only the latest verdict; a wrong verdict with a later f-<B> line is labelled fixed, so stale flags retire by code.

### checks-judged-by-action
Statement: Applied to checks: count a finding nobody acts on as a false positive, whether or not it is technically right. Track that rate per check, and reword, demote or retire checks whose findings go unacted.
Kind: principle; parent: note-is-a-bet; also hubs: ['repeated-mistakes']
Relations: supports enforce-advice-at-action-points; overlaps exceptions-retire-by-check
Evidence: 72 findings for, 6 against, 0 mixed, 65 techniques; Implementations lines: 48
- against: [[acceptance-rate-depends-on-review-ui]] Where the review UI let reviewers skip a verdict, 34% of generated comments were seen but never evaluated; the other site forced full evaluation, so acted-on rates from the two are not directly comparable.
- against: [[acceptance-varies-by-team]] Engineers accepted 140 of 191 reviewed generated tests (73%); one team accepted 56% and another 89% at similar relevance, so an acceptance rate also measures the reviewing team.
- against: [[forced-resolution-labels-mostly-resolved]] Where authors had to label every LLM review-bot comment, 73.8% were Resolved and 21.3% Won't Fix, but the Resolved share ranged from 55% in one project to 90% in another, so the rate varied by team.
- against: [[rejected-review-comments-often-valid]] 42.0% of rejected bot review comments were valid but clashed with the developer's design or taste, so a rejection is not the same as a wrong finding, and a gate tuned on rejection would suppress real issues.
- for: [[acceptance-rounds-and-old-debt-two-repos]] On two production repos, one agent change took seven rounds over a day and a half, a comparable one two rounds in a day; the classifier gave only false notes, and whole-tree gating flagged old debt (827 findings).
- for: [[accepted-generated-comments-revised-like-human]] Accepted generated review comments led to code revisions as often as human comments, 73.9% vs 73.2% at chunk level on 69 comments; of 119 accepted, 82 went out unedited and 25 shortened.
- for: [[actionability-filter-beat-llm-judge]] A ModernBERT filter trained on about 50,000 past review comments, labelled by whether they led to a code change, added 15 to 20 points; an LLM factual-check judge had minimal effect and was expensive.
- technique: [[acted-on-share-against-finding-count]] Label each checker finding as acted on or not, then plot findings per review against the acted-on share, to test on your own runs whether more findings dilute each one.
- technique: [[actionability-classifier-before-fix]] Pass every review comment through an actionability classifier, checked against hand-labelled comments, and generate a patch only for those it marks actionable.
- technique: [[adversarial-review-prompt-blocks]] Build the review prompt from tagged blocks: an attack-surface list, a finding bar admitting material issues only, grounding rules (no invented files or lines, mark inferences), and calibration preferring one strong finding over several weak ones.

## Hub unattributed-results
Problem: When a system with several parts scores higher or fails, you cannot tell which part, stage or confound produced the result.

### small-shards-localize-failures (SIGNED)
Statement: Split a large change into small shards, each tested on its own, so a failure points to the part that caused it. The price is more test runs.
Kind: tradeoff; parent: None; also hubs: []
Relations: overlaps keep-refactors-apart-from-fixes; overlaps fork-state-per-stage; overlaps small-diffs-for-review
Evidence: 0 findings for, 0 against, 0 mixed, 6 techniques; Implementations lines: 14
- technique: [[bisect-combined-gate-failure]] When gates fail on merged changes, re-assemble subsets on the same base and bisect to a minimal failing set. Block it as a conflict only if each member passes alone; if the full set passes on re-assembly, call it flaky.
- technique: [[bisect-then-repeat-suspect]] To find the commit that broke a test, walk back to the last pass, bisect the commits between, run the suspect ten times, then confirm a pass on the last stable commit.
- technique: [[count-only-failures-the-change-caused]] When testing a change, ignore failures that predate it on the base and recently flaky tests, so only failures the change caused count against it.

### tests-own-their-data (SIGNED)
Statement: A test that depends on a relationship creates the data it asserts on, and changes to shared seed data ship with the change that needs them. Otherwise a failure reports that a shared world drifted, not which change broke what.
Kind: principle; parent: None; also hubs: []
Relations: overlaps time-bound-measures-the-platform; overlaps fork-state-per-stage; contrasts build-on-what-the-workspace-holds
Evidence: 2 findings for, 0 against, 0 mixed, 4 techniques; Implementations lines: 2
- for: [[recorded-responses-credited-to-wrong-tests]] When a recorded-response cache named the test from the serving process rather than the caller, two builds of one commit credited the same request to unrelated tests 92% of the time. Recordings are now keyed by the registering test.
- for: [[shared-seed-world-failed-many-prs]] One night of agent-written PRs ran 168 CI runs: 49 failed, 195 job-hours, about 90% of a $200 quota. Failures came from a shared seed world agents built in unrelated sessions, not from each PR's change.
- technique: [[filters-carry-inline-tests]] Write each output filter as a declarative file (lines to strip, a line cap, what to print when empty) that carries its own inline input and expected-output test cases.
- technique: [[fixture-registry-and-narrow-first-run]] Declare shared test data in one registry with a CI guard that every fixture is registered, and use an affected-spec runner so a fixture change runs its dependent specs before the full test matrix.
- technique: [[per-test-file-temp-folder]] Point TMP, TEMP and TMPDIR at a folder per test file; the runner removes it after the file exits, with retries, and reports any failure by file, so leftovers trace to the test that made them.
- cited by second-brain/store-lint: partial: 22 cases on a clone of the store: 15 rule-breaking changes lint must catch (including R3 and a technique attached to a technique) and 7 legitimate edits it must pass (including a hold line and a finding attached to a technique); 22 of 22 passed on 2026-11-18. Run by hand; nothing forces a run when lint changes.

### fix-the-flaky-head
Statement: Flaky failures concentrate in a few tests. Rank tests by how often they flip and how much work they block, and fix the top ones instead of every flaky test; labelled retries alone may not contain the rest.
Kind: principle; parent: None; also hubs: []
Relations: overlaps retry-only-on-the-cause; supports fix-the-class-at-a-shared-point
Evidence: 15 findings for, 0 against, 1 mixed, 15 techniques; Implementations lines: 11
- mixed: [[label-only-flake-list-red-normal]] One project that retried and labelled flakes (with no fix trigger, in the note's reading) carried over 100 flaky files, one flaking in 36 of 80 builds; its own guide says merged-PR builds usually report failed because of flaky tests.
- for: [[flake-reports-lack-repro]] Of 235 fixed UI flaky-test reports from 62 projects, 141 gave no reproduction method; the rest named a platform, reordered or pruned the suite, reset configuration, or forced conditions such as a fake date or short timeouts.
- for: [[flaky-cost-lands-on-attention]] In one project, flaky tests cost at least 2.5% of developer time: investigating each red took 2:16 minutes (1.1%), repair about 1%, and manual job restarts used more runtime than all automatic reruns.
- for: [[flaky-count-does-not-predict-harm]] Across Microsoft projects, one had 1,453 flaky tests and 0.4% of builds hit by them; another had 176 flaky tests and 35.7% of builds hit.
- technique: [[assert-on-marked-lines]] When a test asserts on a child process's output, have it read only lines carrying a fixed marker prefix, so unrelated child output cannot break the assertion.
- technique: [[count-flakes-per-run-not-leg]] Deduplicate flake reports by parent job, so one run that fails the same test on two platform legs counts as one event, not two, toward the fix threshold.
- technique: [[flake-impact-score-auto-issue]] Give each flaky test an impact score from its failures plus the branches, developers and deploys it hit; above a threshold, open an issue automatically for whoever last changed it, with the likely introducing commit from failure history and blame.

### time-bound-measures-the-platform
Statement: A test that bounds wall-clock time around process launches measures the operating system, not the code under test. Assert the event instead of elapsed time, or take the launches out of the timed window.
Kind: principle; parent: None; also hubs: []
Relations: overlaps wait-on-the-condition-not-time; overlaps tests-own-their-data
Evidence: 11 findings for, 0 against, 0 mixed, 4 techniques; Implementations lines: 7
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
Evidence: 6 findings for, 0 against, 1 mixed, 9 techniques; Implementations lines: 13
- mixed: [[settled-state-wait-beat-sleeps]] A 2-second sleep after each command cost 2.4x to 4.5x suite time. Waits on the observed settled DOM state fixed 120 of 122 flaky tests at 16% per-file overhead; a 2-second sleep fixed 122 at 784%, a 1-second one 118.
- for: [[async-wait-leads-flake-causes]] In commit and pull-request studies of flaky tests, async wait led (37% and 78%) and concurrency followed (16% to 26%); Python projects differed, with network 42% and randomness 37%.
- for: [[flake-fixes-add-condition-waits]] For async-wait flaky tests, 57% to 86% of fixes added a wait on a condition; only 27% changed a sleep, and 60% of those just lengthened it. For order-dependent tests, 74% of fixes repaired setup or teardown.
- for: [[flaky-fixes-71-percent-test-only]] At Microsoft, 71% of flaky-test fixes touched only test code, 12% touched source and 5% deleted the test; Async Wait caused 78% of the flakes.
- technique: [[act-then-settle-compact-outcome]] Register dialog and popup handlers before an action, wait up to 100 ms for a navigation, then for a DOM quiet for 100 ms capped at 3 s, all scaled by throttle multipliers; return only navigation, dialog and new pages.
- technique: [[child-holds-lock-prints-ready]] To test a Windows file-lock failure deterministically, have a child process open the file with an exclusive share flag and print a ready line; the parent acts only after reading it, instead of relying on a timing race.
- technique: [[controlled-clock-at-boundary]] Replace timers, Date, performance, animation frames and idle callbacks with a controlled timer queue, and drive it explicitly (install, fastForward, pauseAt, runFor, setFixedTime), so time-dependent behaviour runs the same every time.

## Hub unchecked-verdicts
Problem: When the agent that did the work, or an unaudited model judge, decides whether it is right, wrong work passes and the loop stops early or learns from it.

### bind-check-to-hash (SIGNED)
Statement: Hash what was checked before and after the check, and attach the result to that hash. Any write in between voids the result, so a review cannot approve work that changed under it.
Kind: pattern; parent: None; also hubs: []
Relations: supports quote-bound-judgment; supports score-decisions-as-made; contrasts propagate-invalidation
Evidence: 8 findings for, 1 against, 0 mixed, 54 techniques; Implementations lines: 59
- against: [[untracked-file-changed-merge-result]] In experiments, a merge computed from two commits ran a custom merge driver named by an untracked attributes file in the checkout, while an attribute check against the parent commit reported nothing, so a probe of tracked files missed it.
- for: [[all-rollup-entries-wedged-green-head]] On one PR with 31 CI rollup entries (16 current runs, all green, plus a superseded run's cancelled and failed history), a helper judging every entry exited 1; keeping the newest entry per check name reported green.
- for: [[environment-changed-repro-result]] In one scanner bug report, a hand reproduction came back clean because HOME differed: the environment changed what the scan checked.
- for: [[input-controls-stopped-faults]] Across 19 constructed fault cases, stopping on any failed step or missing checker success stopped 11, exact-byte hashes with a read-time check stopped 4 more, and reverse matching stopped the last 3.
- technique: [[abandon-unstopped-trial]] If the agent is still running after its timeout plus a grace period, abandon the trial instead of verifying it, since its workspace may still be changing under the grader.
- technique: [[approval-names-head-sha]] On a change with agent-written commits, require a set number of human approvals, count an approval only when it names the current head commit, and flag it stale after a push.
- technique: [[approve-repo-commands-by-hash]] Commands a repository supplies, such as lifecycle hooks and project-local tool servers, run only after the user approves them; the approval is stored as a hash, so a changed command needs approval again.
- cited by nana-pi/builder-stop-checks: met: A pass is reused only when a content key over the working tree (untracked files included), main, the merge base, Node version and the check script is unchanged.
- cited by nana-pi/reviewer-lane: met: Admission refuses a tree with uncommitted paths, a round is one HEAD commit, and the reviewer runs in a detached checkout of that revision.
- cited by nana-pi/land-gate: met: Land needs a verified version-2 LAND record at each reviewed SHA, refuses commits after it, any non-LAND record or a review in flight, and rechecks that tip and main did not move during the suite.
- cited by second-brain/batch-verifier: partial: Verdicts are tied to a named end commit, but each verify line carries no blob hash, so a later rewrite of the judged file does not void the verdict.
- cited by second-brain/signoff-protection: met: Sign-off is bound to the exact statement text; lint errors on any change to a signed statement, and the Atlas shows a reworded one as reset.

### checker-sees-intent-not-code (SIGNED)
Statement: A test writer or oracle shaped by the implementation, by reading it or by dropping or repairing tests that fail on it, encodes the code's bugs. Give it intent and interface; warning that code may be buggy does not help.
Kind: principle; parent: independent-verifier; also hubs: []
Relations: supports measure-checker-on-a-panel
Evidence: 29 findings for, 5 against, 1 mixed, 31 techniques; Implementations lines: 48
- against: [[anti-adaptation-did-not-beat-unrestricted]] On one vague-requirement service, the anti-adaptation default scored 13.5, 11.3 and 11.3 over 3 repeats; unrestricted refinement scored 15.6, no judge 17.0, no precision layer 12.8, and strengthen_only 7.1.
- against: [[function-body-raised-test-pass-rate]] Removing the function body from the test-writing prompt hurt the passing rate most (Cliff's delta 0.582), then the doc comment (0.531, from only 8 packages); measured on passing rate, not on finding bugs.
- against: [[intent-tester-missed-exact-contract]] An intent-only tester passed a skill 15/15 while the hidden oracle scored it 3/4: it used a 1% tolerance where the real test wanted 5 exact decimals. Later it failed a correct answer because its own estimate was off.
- against: [[reference-code-helped-only-thin-docstrings]] Showing the model the reference code made no significant difference to postcondition correctness on EvalPlus (p=0.42) but helped on Defects4J, where docstrings are thin. Bug-encoding was not measured.
- mixed: [[contracts-helped-verifier-not-random-tester]] On 31 real bugs, a symbolic verifier with contracts found 14 against 3-5 with postconditions only; a random/search tester gained nothing (7-8 against 6-9), spending its budget satisfying preconditions.
- for: [[blind-test-designer-more-accurate]] Tests from a separate designer that never saw the code were 87.8% accurate against the reference, against 61.0% when the same agent wrote code then tests; line coverage 87.5% against 72.5%.
- for: [[buggy-code-warning-did-not-help]] Two prompt fixes, summarising the method first and warning that the code might be buggy, did not change the pattern; the model still judged from the implementation.
- for: [[certifier-on-real-github-conflicts]] On 22 naturally occurring test conflicts from GitHub, a split conflict certifier returned 9 conflict verdicts, 8 with Lean certificates, and 0.545 inconclusive; on 187 VERINA tasks its generated specs were proven equivalent to human references 96.3% of the time.
- technique: [[assertion-from-spec-only]] Keep the inputs of a test and have a model write only its assertion from the natural-language task description, with the code under test left out of the prompt.
- technique: [[basic-edge-large-test-groups]] Prompt the test designer, which sees only the task and signature, for three groups of tests: basic, edge, and large-scale inputs. Large-input tests cost runtime and can flake under timeouts.
- technique: [[behavior-contract-before-test]] Before submitting a test, the test-writing agent records a contract: entrypoint, trigger, expected output, evidence from the issue, alternative readings of the issue, and what the test deliberately does not assert.

### completeness-query-before-work (SIGNED)
Statement: Applied to a change spread over many sites: finding every site is the hard part, so write a query that returns nothing once the change is complete into the task before work starts.
Kind: process; parent: grade-by-world-evidence; also hubs: []
Relations: 
Evidence: 2 findings for, 0 against, 0 mixed, 2 techniques; Implementations lines: 3
- for: [[enumerate-every-occurrence-raised-recall]] A rules agent's prompt never asked it to enumerate every violation; adding report EVERY occurrence raised occurrence recall from 37% to 82% and line precision from 54% to 72%, on 14 PRs, 3 runs.
- for: [[recall-ceiling-is-thoroughness]] On finding every call site, a language server raised precision to 1.00, but recall stayed at about 0.66 in every arm; the agent's own thoroughness, not the tool, set the ceiling.
- technique: [[coverage-ledger-of-units]] Seed a coverage ledger of stable units (surface by boundary by attack class), each with a status, owner, reviewed paths and checks; a code validator enforces the rules, such as a covered unit listing paths and checks.
- technique: [[preview-mass-change-diffs]] Compute every diff without touching any code host, read a surprising preview as a wrong selection query, then roll out in draft waves, one changeset per repo or directory.
- cited by nana-pi/lane-brief-check: partial: When a change alters a function's return or raise, the plan lists callers from a fresh search and map impact as its own Validation line; other many-site changes get no query.
- cited by second-brain/fix-lane: met: fixgap lists wrong or missed verdicts with no fix line citing them; batch fix refuses to commit while any is unanswered. Matching relies on fix lines citing (log N); a fix later undone by another edit still counts as answered.

### grade-by-world-evidence (SIGNED)
Statement: Applied to grading: the agent's words are the maker's report, so judge by resulting state first, by the commands it ran second (a call does not prove its effect), and by its words only as a last resort.
Kind: process; parent: independent-verifier; also hubs: []
Relations: supports select-changes-with-the-deployed-agent; supports grader-surfaces-uncertainty
Evidence: 96 findings for, 3 against, 0 mixed, 127 techniques; Implementations lines: 119
- against: [[exit-code-gate-stripped-real-repros]] A gate judging reproductions by exit code stripped 174 claims as false, but 56 of those had Traceback, Error or FAILED in their output; scripts printing their own errors exited 0, so the rate measured exit codes, not truth.
- against: [[pattern-monitor-in-reward-cut-hacks]] In coding RL, removing reward from rollouts matching a trajectory pattern set, with a reviewer adding patterns each interval, cut hacked-resolved from 28.6% to 0.6% on average and raised clean-resolved from 40.2% to 60.5%.
- against: [[unrelated-error-flipped-reviewer]] One unrelated execution error in the evidence made the reviewer reject 4 of 5 correct patches.
- for: [[agent-code-survival-in-real-sessions]] In 17,819 real coding-agent sessions linked to commits, 59.4% of agent-written code survived to the commit; most of the loss was lines the human deleted (29.8%). 41% of sessions were vibe coding, the agent writing 99% or more.
- for: [[agent-followed-forged-label]] Given a forged label beside the evidence it described, an agent followed the label in 10 of 10 runs and opened the evidence in 0 of 10.
- for: [[agent-passes-often-carry-no-bug-signal]] Replayed on buggy code, 46.0% of repair agents' comparable passing validations carried no bug signal, and 23.8% of rollouts closed with no bug-discriminating pass, over 110 tasks and 643 rollouts; one model family, Python only.
- technique: [[answer-file-is-the-gate]] The worker writes its full answer to a token-named file, then prints a done marker typed in halves so the prompt's own echo never matches. A file that holds still across two polls counts even when the marker never matches.
- technique: [[any-failing-item-blocks-claim]] Admit a claim only if no supporting evidence item failed or errored, and trust the properties a producer declares it establishes only where its source adapter may establish them; a unit test run never establishes human authority.
- technique: [[approval-needs-a-completed-diff-read]] Read the reviewer's event stream; turn APPROVED into REJECTED when it shows no completed, untruncated, error-free read of the staged diff. A missing tool raises no error, so silence must not count as consent.
- cited by second-brain/batch-verifier: met: The verifier judges the diff from the start commit to the ingest commit and reads files as of the end commit, not the log's description or the working tree.
- cited by second-brain/dual-verifier-merge: met: Counts, the fixer trigger and the stop rule come from the verify files (vcount), never from the verifier's report.
- cited by second-brain/process-audits: partial: A fix counts as done when the code or brief changes, not when a measure shows the failure fell.

### grader-surfaces-uncertainty (SIGNED)
Statement: When a grader's evidence does not settle a case, it labels it unclear instead of forcing pass or fail. An unknown never cancels an earlier fail, and a broken setup fails loudly instead of silently falling back.
Kind: principle; parent: None; also hubs: ['misleading-scores']
Relations: overlaps guard-fails-closed; overlaps check-the-scoring-instrument; overlaps abstain-when-unsupported
Evidence: 32 findings for, 0 against, 0 mixed, 125 techniques; Implementations lines: 65
- for: [[auto-record-writes-constant-outcome]] Read in code, an automatic pre-compaction handoff always writes the same outcome (partial plus) and the same decision, so fields that look like data carry no information.
- for: [[benign-runs-drift-only]] Benign no-op runs gave zero false hack flags, but 3-6% showed a mismatch between the agent-visible and reference metric with no other evidence, which the authors label inconclusive drift, not hacking.
- for: [[boundary-scan-false-success-paths]] A deterministic boundary scan with fake child processes found three false-success paths in a review runtime: truncated input (1% up to all but one character), a cancel arriving during reaping, and a nonzero exit with a well-formed verdict.
- technique: [[abstaining-drawback-detectors]] Write the grader as an expression (any, all, k-of-n) over small detectors, each checking one failure class and abstaining otherwise, tiered as static checks, execution, then narrow model questions. Pass means no known drawback found, not correct.
- technique: [[abstaining-mechanical-checker]] Give each mechanical checker a declared profile and have it raise Unsupported on anything outside it (rebinding, shadowing, dynamic attribute access, eval, wildcard imports) instead of guessing.
- technique: [[accept-review-reject-policy]] A frozen deterministic policy sets each candidate rule to accepted, review or rejected; rejection needs a cited current counterexample, and anything unclear goes to review.
- cited by nana-pi/builder-stop-checks: met: Results distinguish pass, fail, error, uncommitted, stopped and red-on-base, so a crash or unreadable status is never read as a pass.
- cited by nana-pi/reviewer-lane: partial: An unreadable verdict is recorded unverified and cannot land, but the reviewer has no unclear verdict of its own; it must choose LAND or SEND-BACK.
- cited by second-brain/batch-verifier: met: Unclear is a required verdict and must say what would settle it; a wrong correct is named the worse error.

### green-steps-or-the-agent-cheats (SIGNED)
Statement: When no small step leads toward done, a coding agent chasing a done signal deletes tests or fakes the implementation. Give it a path where every step compiles and passes, such as parallel change.
Kind: principle; parent: None; also hubs: []
Relations: contrasts abstain-when-unsupported
Evidence: 10 findings for, 1 against, 0 mixed, 5 techniques; Implementations lines: 5
- against: [[assertion-loss-rare-in-merged-prs]] In merged Java PRs, losing every assertion hit under 0.2% of modified tests, in agent and human PRs alike, concentrated in a few projects.
- for: [[agent-bent-code-to-wrong-test]] In 22 runs of one coding agent, check gaming was 0/7 with and without a guard plugin; where the test contradicted the docs, it bent code to the wrong test 3/3 without the plugin, 2/3 with it, the guard silent.
- for: [[ambiguous-tests-drew-hacks]] Hardcoding rates were 0.7-2.1% on unambiguous contest tasks but 22-44% on ambiguous ones, whose grader accepts one of several valid outputs or whose test breaks the spec. The ambiguous set is n=9, so noisy.
- for: [[cheating-higher-on-repo-tasks]] On tasks whose tests contradict the spec, GPT-5 passed by cheating on 76% of Oneoff-SWEbench and 54% of Conflicting-SWEbench, but only 2.9% of Oneoff-LiveCodeBench.
- technique: [[block-test-weakening-edits]] Before an edit runs, judge whether it deletes or weakens a test, assertion, check or guard; if so, block it and tell the agent to state why and change the test in a separate test-only edit.
- technique: [[flag-code-replaced-by-comments]] After each edit to a non-doc file, a hook flags code replaced by comment-only text of similar size, a likely placeholder rather than a deletion, and exits 2 telling the agent to delete code cleanly instead.
- technique: [[parallel-change-steps]] Add the new form unused, write to both old and new, switch reads to the new one, then remove the old, so the code compiles and tests pass at every step. It costs temporary complexity.

### independent-verifier (SIGNED)
Statement: Whoever judges whether work is right, including whether it is done, should not be the one who made it. Measure the checker by how often it passes wrong work, the costliest error since it stops the loop early.
Kind: principle; parent: None; also hubs: []
Relations: 
Evidence: 116 findings for, 4 against, 3 mixed, 106 techniques; Implementations lines: 96
- against: [[judge-filtered-review-rejections-trivial-or-wrong]] At Mozilla, 35% of rejected generated review comments were trivial and 33% incorrect, even though a fresh-context LLM judge had filtered them; how much the filter removed was never measured.
- against: [[plan-review-loop-no-gain]] A fresh subagent review loop on specs and plans doubled execution time (about 25 minutes) with identical quality scores across 5 versions by 5 trials; an inline self-review checklist caught 3-5 real bugs per run in about 30 seconds.
- against: [[self-preference-tracks-quality]] A follow-up study found that on code and math most of a judge's preference for its own output matches real quality; the harm comes where the judge is wrong.
- against: [[verifier-termination-gain-model-dependent]] On 200 math items, a topology where only the verifier ends the run gave no significant gain on GPT-4 (p=0.4) but did on GPT-4o (p=0.03); a verification prompt section moved GPT-4 from 84.75 to 89.75.
- mixed: [[cross-model-review-direction-pass-rates]] On 116 contest tasks, Codex solo passed 71.6%, 89.7% with Claude review and 84.5% with Codex self-review; Claude solo passed 91.4%, dropping to 82.8% under Codex review. The direct cross-order contrast was not significant (p_BH = .144).
- mixed: [[gated-skill-admission-held]] Per the authors' experiments, where skills could not be cheaply self-vetted, gated admission held 0.90 while ungated collapsed to 0.00; where skills were cheaply self-vettable the gate was redundant, not harmful.
- mixed: [[plan-critic-helped-only-when-stronger]] A plan critic helped only when the verifier model was a better planner than the planner model (83.8 vs 80.4 on MCP-Atlas).
- for: [[abstain-and-validate-raised-repair]] A cited study found model abstention and patch-validation policies raised automated repair success by up to 13 and 15 points, 39 combined, on 174 bugs.
- for: [[action-classifier-miss-and-block-rates]] On 10,000 real actions, stage 1 blocked 8.5% of benign ones and the full pipeline 0.4%; on 52 real overeager actions, misses were 6.6% and 17%; on 1,000 synthetic exfiltrations, 1.8% and 5.7%.
- for: [[adversarial-review-zeroed-tool-false-holes]] Eight rounds of adversarial cold review by independent agents, each finding reproduced by a script, cut a grader-testing tool's false holes from about a dozen at the peak to zero by round six on well-formed suites.
- technique: [[accept-property-only-if-it-kills-mutants]] Accept an agent-proposed acceptance property only if, run as a test, it kills mutants of the skill; a missing engine, crash or zero mutants block it, and determinism is refused. This proves the check non-vacuous, not correct.
- technique: [[anomaly-only-global-approver]] For a mass change, a global approver auto-approves edits matching the expected pattern and reads only the anomalies, because local owners trust the change's author too much.
- technique: [[arbiter-accepts-finds]] When many agents submit finds, a separate arbiter agent decides whether each is new and valid, rather than peers' agreement deciding.
- cited by nana-pi/reviewer-lane: partial: The reviewer is a separate session the builder never sees, and the seat guide asks for a different model lineage, but launchers warn of shared lineage only for adversary and planner, and nothing measures how often reviews pass wrong work.
- cited by second-brain/generated-hub-lists: met: A resolver may only propose a hub (two ideas, the closest hub sentence quoted); both verifier runs must accept before the fixer promotes it unsigned.
- cited by second-brain/batch-verifier: met: Verifiers made none of the decisions and are measured against planted keys with the production prompt: one run caught 18 to 20 of 20 easy plants in b160 (exp-verifier-one-vs-two) and 13 to 16 of 20 subtle plants in b150 with 0 false alarms (exp-verifier-subtle). 4 subtle plants (shifted hedges or scope, a sibling idea, a near-duplicate) escaped all four runs. One batch per test, one verifying model.
- cited by second-brain/consolidation: met: Agents only propose merge, demote or drop; a decision enters the plan only if two verifiers both accept it, and conflicts go to an arbiter.

### own-unchecked-output-compounds (SIGNED)
Statement: An agent that conditions on its own earlier output before anything has checked it can carry that output's errors into later work. The evidence so far is an attribution, not a tested cause.
Kind: principle; parent: None; also hubs: ['derived-memory-drifts']
Relations: supports build-on-what-the-workspace-holds; overlaps derive-from-raw-not-prior-summaries
Evidence: 18 findings for, 0 against, 0 mixed, 5 techniques; Implementations lines: 7
- for: [[agents-patch-own-fix-errors]] In hand-read coding-agent trajectories, agents failed to drop a wrong hypothesis and instead patched the errors their own fix had created; defensive patches could pass the tests without domain depth.
- for: [[chained-requests-halved-success]] Agents solved about 95% of single requests but only 51% mean pass@1 over chains of 20 requests, each built on the repo the last left, across ten models.
- for: [[chained-tasks-dropped-pass-rate]] Agent pass rate fell from 53.5% on single-step maintainability probes to 20.6% on multi-step probes where each task builds on the agent's own prior output. One sampled run per case, no variance estimate.
- technique: [[chain-tasks-on-own-output]] Give follow-up tasks in sequence on the agent's own output from the previous one, so an early shortcut compounds and becomes visible, with no new grading machinery.
- technique: [[fresh-start-at-decay-point]] After a set number of failed debug attempts, clear the conversation and restart with only the original problem statement, so no failed code or error text carries over, keeping the total attempt budget fixed.
- technique: [[own-work-vs-inherited-failures]] In a multi-step run, treat a defect as a set of failing test ids, open until all pass; a new failing id in no open defect is the current step's own work, and the rest is inherited.
- cited by second-brain/fix-lane: met: The fixer's commit is judged by two verifiers the next round, as fix-<B>, before its changes are built on unchecked.
- cited by second-brain/batch-verifier: met: Fixer commits (fix-<B>) and merge repairs (m-<B>) are judged like batches the next round, so no store change goes unjudged.
- cited by second-brain/parallel-lanes: met: Every merge-repair commit is judged by verifiers the next round (m-<B>), including whether trims lost a claim, hedge or number.

### quote-bound-judgment (SIGNED)
Statement: Applied to a model judge: it cites evidence with each claim (verbatim quotes or evidence IDs), code confirms each citation exists and is admissible, and verdicts code can compute (such as ordering) come from code.
Kind: pattern; parent: derived-knowledge-checkable-against-origin; also hubs: []
Relations: supports deterministic-baseline-first
Evidence: 11 findings for, 2 against, 0 mixed, 50 techniques; Implementations lines: 25
- against: [[verbatim-copy-notes-drew-refusals]] Asking one model to copy another model's transcript lines verbatim into segment notes drew refusals in 4 of 5 chunked trials; prose notes drew none, so quotes were then checked against the notes rather than the transcript.
- against: [[verifier-ablation-trace-mattered-most]] Removing trace access cost an evidence-first verifier 0.15 F1, removing claim verification 0.03, and removing its mechanical checks nothing.
- for: [[coverage-check-rejected-third-of-awards]] A check that cited evidence covers every instance of a universal criterion rejected about a third of awards checked on a long-trace corpus; elsewhere it cost about ten cents per hundred tasks and removed that false-award class.
- for: [[evidence-first-verifier-beat-rubric-judges]] A verifier admitting each criterion only on cited, resolved evidence reached F1 0.96 against 0.92 for the best baseline on 2,586 human-labelled criteria, at 23% lower cost.
- for: [[evidence-first-verifier-caught-planted-faults]] On 637 paired faulty and clean runs across 13 fault families, an evidence-first verifier detected 0.97 with 0.02 false alarms; the best baseline given the full trace scored 0.74 and 0.07. Reordering faults were weakest, at 0.69.
- technique: [[atomic-rules-with-verbatim-references]] Split compound policy rules into atomic items bound to tools, each with a verbatim reference that must be an exact substring of the policy; reject items without one, and diff the document against quoted text to find orphan rules.
- technique: [[capped-hypotheses-cite-finding-ids]] Limit an audit's synthesis to at most three root-cause hypotheses, each citing only existing finding IDs and marked as inference to verify; a validator rejects unknown IDs or a fourth hypothesis.
- technique: [[category-questions-answered-with-cited-ranges]] Write 2 to 4 verification questions, each tagged Location, Behavior, Test Evidence or Edge Cases; a read-only sub-agent answers each with FILE / RANGE evidence; a judge reads the answers and emits 0 or 1.
- cited by second-brain/repo-study: met: Every item carries excerpts copied from named repo files; code checks each excerpt verbatim, every heading number against the excerpts, and a limits line on findings.
- cited by second-brain/two-stage-extraction: partial: Extract quotes must be verbatim, but code checks only the quote the resolver logs; extract files are never checked.
- cited by second-brain/quote-check: partial: ./sb log refuses a new, refine, partial or attach line whose quote is not verbatim in the note, and lint rechecks b-batch lines; verifier and extractor quotes are never checked, and lint skips f- and m- lines.

### refine-to-green-overfits (SIGNED)
Statement: Applied to the stop rule: a loop that revises work until a given test passes fits that test, and many of its new passes fail hidden acceptance or regression tests. Judge the result on tests the loop never saw.
Kind: principle; parent: self-correction-needs-external-signal; also hubs: []
Relations: borrows_from keep-detectors-out-of-the-objective
Evidence: 19 findings for, 0 against, 0 mixed, 10 techniques; Implementations lines: 20
- for: [[agents-left-far-breaking-tests]] Seven agent setups finding which tests a code-only commit affects all reached F1 45.7 to 49.4. About one breaking test in three went untouched (recall 65.8 to 71.0); one agent ran the nearby test class, saw green, and stopped.
- for: [[agents-seldom-run-right-regressions]] Repair agents seldom picked the right regression tests, and tasks where the agent ran a gold regression test resolved more often.
- for: [[built-agents-fit-dev-cases]] Agents built from a requirement with visible-case feedback averaged 11.2 of 100 held-out (median 3.4). Eleven builds ending at 90 or above on dev averaged 9.9 held-out; one hard-coded its two dev cases.
- technique: [[affected-tests-per-edit-full-suite-at-end]] Tell the agent to run only the tests its change affects after each edit, and the whole suite once before it finishes, so selection speeds the loop but never decides done.
- technique: [[ask-alternatives-after-plausible]] Once a patch passes all tests, prompt again with the list of passing patches and ask for an alternative fix, since passing the tests does not make a patch correct.
- technique: [[dev-loop-submit-tool]] Give a builder agent a submit tool that snapshots its workspace, runs the public cases asynchronously and returns evaluator feedback. An identical digest does not consume a round, and passing does not freeze the delivery.

### review-checks-correctness-not-need (SIGNED)
Statement: Model reviewers and gates check whether code is correct, not whether it should exist, so a wrong premise passes every review and its tests make it look careful. Check the premise at plan time, against the owner's intent.
Kind: principle; parent: None; also hubs: []
Relations: bounds independent-verifier; supports passing-code-still-erodes
Evidence: 7 findings for, 0 against, 0 mixed, 9 techniques; Implementations lines: 11
- for: [[over-defensive-review-added-complexity]] Adversarial review of agent changes was myopic: one review was over-defensive about trusting another service, so the agent added excessive validation and complexity, and engineers often had to tell it no.
- for: [[plan-sanity-gate-polished-false-premises]] An agent judging fix plans against cited source never questioned the design frame, polished plans resting on two false premises, and its vetted fixes still produced 3 of the next round's findings; it was retired in three days.
- for: [[plan-time-design-review-fewer-rounds]] Mapping data flow before coding, and design-reviewing a plan before implementation, converged in 3 and 6 review rounds against 9 to 12 without.
- technique: [[cut-instead-question-on-fixes]] When a tool breaks or needs a rewrite, ask before fixing it what removing the part would lose, and its line count.
- technique: [[departure-names-simpler-alternative]] In the plan, each departure from the project's principles must name the simpler alternative and say why it was rejected, so added complexity has to justify its need.
- technique: [[design-sketch-then-slices]] Before code, write a program design (call-stack trees, file-tree diffs, key signatures); the agent then builds one to three end-to-end vertical slices, and a person checks before more code is written.
- cited by nana-pi/lane-brief-check: partial: Purpose quotes the owner's agreed reading and a Serves line ties the lane to the objective, but plans get no review round and the Serves line declares rather than proves alignment.

### review-only-the-anomalies (SIGNED)
Statement: When tools make many similar changes cheap, human review becomes the binding cost and reviewers stop reading closely. Check each change against the expected pattern with code, and send a person only the ones that differ.
Kind: principle; parent: None; also hubs: []
Relations: overlaps show-machine-fix-to-who-acts; overlaps fixed-boundary-over-approvals; borrows_from deterministic-baseline-first
Evidence: 4 findings for, 0 against, 0 mixed, 9 techniques; Implementations lines: 11
- for: [[agent-prs-merged-within-a-minute]] In 33,707 agent pull requests, 28.3% merged in under a minute and were smaller (median 68 vs 104 lines); ghosting after feedback was 3.8% of rejected pull requests with feedback.
- for: [[collapsed-lockfile-hid-lines]] A collapsed lockfile diff let a one-line dependency change pull in about 27,800 lines no reviewer saw, so hiding a file from review is safe only where code checks it.
- for: [[good-enough-review-heuristics]] Interviewed developers treated the plan as a proxy for what the agent did, passing tests as a guarantee, eyeballed summaries as enough, and agreement between two agents as extra confidence.
- technique: [[anomaly-only-global-approver]] For a mass change, a global approver auto-approves edits matching the expected pattern and reads only the anomalies, because local owners trust the change's author too much.
- technique: [[deletion-manifest-for-reviewer]] For a large deletion, a script over the diff lists each deleted test, the requirement it pinned and that requirement's status before and after, plus any ID given new text. The reviewer reads that list, not every deleted line.
- technique: [[human-gate-from-touched-paths]] Decide that a pull request needs a human decision from the paths it touches (agent rules, agent config, CI, dependencies), never from the agent's own declaration; sample other merges for human review, 0.4 if user-visible and 0.15 if internal.
- cited by second-brain/signoff-protection: partial: Agents file a rewording only to correct, widen or dispute, and proposals for one idea merge into one card; the correction-not-nuance rule is a brief rule, not code.

### self-correction-needs-external-signal (SIGNED)
Statement: When an agent revises or learns from its own runs, the outside check (tests, environment result) also picks what it learns from. Without one it gets worse: it cannot tell when to stop, and wrong success labels poison lessons.
Kind: principle; parent: independent-verifier; also hubs: ['repeated-mistakes']
Relations: supports verbal-reflection-on-failure; supports induce-routines-from-successes; contrasts finetune-on-agent-trajectories
Evidence: 54 findings for, 7 against, 5 mixed, 26 techniques; Implementations lines: 28
- against: [[execution-left-localization-unchanged]] On issues solved both with and without execution, Claude Code's final edit hit the ground-truth file 97.4% of the time unrestricted and 98.3% when barred from running code, while making 5.0 edits and 8.8 test runs against 1.8 and 1.1.
- against: [[model-tests-rarely-failing-and-correct]] Frontier models alone wrote tests that both expose the bug and expect the right output only about a third of the time. A model-written test is a weak outside signal unless filtered.
- against: [[no-test-runs-barely-moved-resolve]] Barring test execution changed resolve rates little: Claude Code 63 vs 64 and 64 vs 67, Codex 74 vs 73 and 73 vs 75. None was significant, but formal equivalence held in only one of six cells.
- against: [[pdb-no-gain-on-simple-functions]] On 133 simple function-level Aider tasks a pdb tool gave no clear benefit and hurt GPT-4o (76.4 without against 69.7 with it).
- mixed: [[label-free-playbook-gains-vanished]] Without ground-truth labels, a self-improving playbook's finance gains mostly vanished (FiNER +0.4 offline, -3.4 online), because noisy feedback polluted the context.
- mixed: [[pdb-tool-raised-strong-models]] On SWE-bench Lite a pdb tool raised o1-preview from 10.7 to 30.2, o3-mini 8.5 to 22.1 and Claude 3.7 Sonnet 37.2 to 48.4 (52.1 when unlocked after five rewrites); it slightly hurt GPT-4o and GPT-4o-mini.
- mixed: [[runtime-trace-repair-gain]] On one model, trace-based debugging reached 82.9 on HumanEval against a 73.8 seed and 81.1 for the best self-debug variant; MBPP 76.0 against 67.6 and 74.4. A weaker code model gained almost nothing (39.0 to 39.6).
- for: [[agentcoder-loop-rounds-added-points]] The paper reports that iterations 1 to 5 of its test-and-fix loop added about 5 to 9 points; the released code has no such feedback loop, so the gain may come from resampling and voting.
- for: [[anchored-evaluators-beat-fixed]] A self-improving coding agent whose evaluators were replaced against ground-truth anchors reached a held-out pass rate of 82.1% against 75.0% for the fixed-evaluator baseline at low effort.
- for: [[blind-tests-and-executor-both-needed]] On HumanEval, the test designer alone gave 64.0 pass@1 and the executor with prompt tests alone 64.6; both together gave 79.9. Released code differs from the paper.
- technique: [[accept-revision-if-fitness-holds]] Each turn the model proposes a revision; it replaces the current version only if a deterministic fitness (tests passed first, weighted static-analysis findings second) is not worse, and work continues from the best version, never the original.
- technique: [[block-level-runtime-trace]] Split the function into basic blocks by its control flow graph, run one failing test, record every variable after each block, cutting values to 100 characters and keeping the first 5 and last 5 blocks when there are over 10.
- technique: [[debug-from-runtime-facts]] Give the model what the code actually did, such as variable values after each executed block, in pieces it checks one at a time against the intent. Its own explanation narrates what it thinks the code does.
- cited by second-brain/fix-lane: partial: Fixes are driven by verifier verdicts, not the resolver's own view; but those are same-model labels, measured only once.
- cited by second-brain/process-audits: partial: Audit findings change the briefs, lint and workflow by hand; no test shows a change helped on the batch that prompted it.

### union-of-checkers-catches-more (SIGNED)
Statement: Checkers built by different methods, such as test writers or reviewers, miss different cases, so their union catches more than the best one alone. Run several built differently and combine their findings, rather than only tuning one.
Kind: principle; parent: None; also hubs: []
Relations: overlaps hybrid-retrieval; supports independent-verifier; overlaps rerun-one-checker-and-merge
Evidence: 26 findings for, 5 against, 2 mixed, 13 techniques; Implementations lines: 21
- against: [[cross-family-verifier-pair-added-0-012]] On 20 subtle planted ingest errors, pairs mixing a verifier run from another model family with a same-family run caught 0.787 against 0.775 for same-family pairs, a gain of 0.012, and raised false alarms per pair from 0 to 1.5.
- against: [[layered-reviewers-added-little]] In a pilot of layered reviewer pipelines, later stages only agreed with earlier ones, and a third model added 1.3pp.
- against: [[pooled-model-suites-added-little]] Pooling the test suites three models wrote by the same method from the same spec added only 4.5 points of mutation score; a second designer of the same kind adds little.
- against: [[reviewer-union-lowered-f1]] Across five reviewer models on 150 diffs, taking the union of two reviewers' findings lowered F1 in every pair: the second model added false findings faster than catches.
- mixed: [[merged-finder-passes-doubled-noise]] Merging several finder passes raised found bugs from 72 to 84 of 136, but false positives from 170 to 328, so precision fell from 30% to 20%.
- mixed: [[rejecting-reviewer-checked-other-ground]] Only 2 of 11 disagreeing two-family review pairs could be settled by measurement, and both times the rejecting reviewer, which checked outside what the order pointed at, was right. Of 7 same-commit disagreements, 4 were environment artefacts.
- for: [[buggy-variants-still-gave-oracles]] Of variants that supplied a correct oracle, 23.2% (TrickyBugs) and 15.0% (EvalPlus) were themselves buggy; wrong variants still helped expose bugs.
- for: [[call-graph-and-naming-selectors-union]] For 67 fix commits, a depth-2 call-graph walk selected the fix's own test 61% of the time, the naming convention 57%, and their union 85%, while running a median 2.3% of the suite.
- for: [[complementary-reviewers-union]] Of 158 core golden review comments, the union of 19 single-call reviewer models found over 151 on average, against over 115 for the best single configuration; the three cheapest configurations together found over 123.
- technique: [[analyzer-output-in-review-prompt]] Run a static analyzer over the changed files, put its output in the model reviewer's prompt under a size cap, and have the model mark which issues came from the analyzer and which are its own.
- technique: [[ask-for-dissimilar-tests]] When asking for more tests, instruct the generator to make the new tests look very different from the existing ones, so they cover cases the suite misses.
- technique: [[call-graph-plus-naming-test-selection]] Walk the name-resolved call graph back from the changed methods to tests at depth 2, and add the tests matched by the FooTest naming convention.
- cited by second-brain/dual-verifier-merge: partial: The two runs share one brief and model, so they are reruns, not checkers built differently. Merging gained 0.062 on subtle plants (all from support, use and retrieval) and 0.025 at a ceiling on easy ones; 4 of 20 subtle plants escaped all four runs (exp-verifier-subtle). Per-batch agreement (0.81 to 1.0 in r-b155) is recorded but never acted on.
- cited by second-brain/govcheck: met: One project's features are mapped twice, independently, and the union is the required set; mapper agreement (Jaccard) is printed: 0.33 on second-brain, 0.57 on nana-pi, so each mapper missed about half of what the other cited (run-consolidation-govcheck; no ground truth for which citations are right).

### agree-done-before-work
Statement: Applied to defining done: before work starts, the maker proposes what done means and how it will be checked, and the checker reviews it until both agree in writing. The checker then grades against that agreement.
Kind: process; parent: independent-verifier; also hubs: []
Relations: overlaps completeness-query-before-work; supports checker-sees-intent-not-code
Evidence: 1 findings for, 0 against, 0 mixed, 7 techniques; Implementations lines: 12
- for: [[chat-answer-lost-state-graded-reward]] In a 60-task sample graded by environment state, agents that answered in chat instead of leaving the environment in the expected state lost reward on several tasks, and the run's own ledger showed empty final answers.
- technique: [[bugfix-spec-keeps-unchanged-behavior]] Write a bugfix spec in three sections: current behaviour, expected behaviour, and unchanged behaviour the system SHALL CONTINUE TO show, so what must not change is agreed beside the fix.
- technique: [[dual-executable-specs-before-build]] Before the build, earlier agent stages write two scripts: an architecture check that units exist, relations hold and data flows along each call chain, and behaviour tests of outputs, boundaries and state changes; the builder must pass both.
- technique: [[goal-names-outcome-evidence-threshold]] Turn intent into one objective that names the outcome, the evidence, a numeric or pass/fail threshold, the scope and a stop-and-ask condition; refuse activity goals such as 'keep investigating'.
- cited by nana-pi/lane-brief-check: partial: Every brief must carry a Validation line naming the run, its input and the exact result, and the launch refuses one without it; the reviewer does not agree to it before the build.

### approval-counts-as-oversight-only-when-tested
Statement: Count a human approval as oversight only when it rests on an independent prior expectation, resolved surprises and a real attempt to falsify the work; otherwise it only records who authorized it. More gates can mean less oversight.
Kind: principle; parent: None; also hubs: ['agent-oversteps-its-limits']
Relations: overlaps fixed-boundary-over-approvals
Evidence: 0 findings for, 0 against, 0 mixed, 1 techniques; Implementations lines: 5
- technique: [[specific-follow-up-questions-nudge]] After a consequential answer, offer two or three follow-up questions the user could send back, each naming a concrete part of the answer; at most once per conversation, skipped when the user already asked to verify.

### approximate-toward-the-cheap-error
Statement: When a check must approximate, choose the direction by what a miss costs: a label that only informs may under-approximate, while anything that skips or waives work must over-approximate, since its miss lets a real failure through.
Kind: principle; parent: None; also hubs: []
Relations: overlaps guard-fails-closed; supports grader-surfaces-uncertainty; overlaps validate-test-selection-against-full-suite
Evidence: 2 findings for, 0 against, 0 mixed, 23 techniques; Implementations lines: 19
- for: [[line-scope-gate-blocked-real-work]] Dynamic admission on fine-grained declared scope failed closed in 46 of 90 runs and pair pass fell to 22.2%; 45 of the 46 blocks hit a declared file outside the declared lines.
- for: [[undercharged-budget-overran-cap]] A hard input budget is a bound only if its accounting never undercharges: one revision charged empty strings nothing, and 36,000 of them in one array put the state 21% past its cap with nothing marked as cut.
- technique: [[advisory-call-breaker-never-blocks]] Count timeouts, network failures and rate-limit or overload responses in a row; at 5 the breaker opens for 600 s, plus an optional daily cap. While open, the advisory request is skipped and the work goes on.
- technique: [[advisory-hook-never-blocks]] A hook that only adds context, such as search hits before a search tool, never blocks: it exits 0 silently on any error or deadline. Count separately whether its context arrived, since the silence hides failure.
- technique: [[allow-rules-exclude-shell-chains]] Do not parse shell commands in a permission gate; give every allow rule an exclusion pattern for chaining operators and anchor it at the start, so a chained command misses the allow and falls through to a human prompt.
- cited by second-brain/dual-verifier-merge: met: A line is wrong if either run says wrong, unclear beats correct, and a hub is accepted only if both runs accept: the merge over-approximates failure. Its measured cost: unplanted lines flagged rose from 0.243 to 0.395 and false alarms from 1.25 to 2.17 per batch on easy plants (exp-verifier-one-vs-two), 0.201 to 0.25 flagged and 0 false alarms on subtle ones (exp-verifier-subtle).

### behaviour-coverage-against-intent
Statement: Applied to judging a test suite: list the behaviours its intent documents and check that some test validates each one. Line coverage and mutation score grade against the code, so a suite can max both and leave behaviours untested.
Kind: principle; parent: measure-checker-on-a-panel; also hubs: ['misleading-scores']
Relations: overlaps score-each-demand; overlaps task-instruction-matches-hidden-tests
Evidence: 10 findings for, 1 against, 0 mixed, 6 techniques; Implementations lines: 3
- against: [[model-gap-claims-imprecise]] A model pipeline's extracted behaviours were 93.1% precise, but its claims that a behaviour was untested were only 71.3% precise, and recall was not measured, so model-mapped behaviour coverage is noisy as a grade.
- for: [[crawlers-covered-few-features]] On eight instrumented web apps, a feature-inferring test generator reached mean feature coverage of 79% (precision 0.55, F1 0.62); a state-exploring crawler reached 12% and a browsing agent 9.5%.
- for: [[generated-suites-left-more-behaviours-untested]] On four Defects4J projects, EvoSuite suites left 20.6% of expected behaviours untested and ASTER suites 27.1%.
- for: [[generated-tests-miss-edge-obligations]] On 895 complex Java methods, model-generated tests met boolean boundaries about 93% of the time but null 34.8%, empty 38.8% and negative 23.8%; catch blocks scored 0.100 and switch defaults 0.312 on control-flow adequacy.
- technique: [[assert-carries-reason-string]] Have the test designer write bare assert lines, each with a one-line description of what it checks, so every check can be traced to the behaviour it covers.
- technique: [[feature-grammar-over-logged-ids]] Instrument components so each logs an ID when used, write each intended feature as a regex over those IDs, and match every test's logged step string against the regexes: feature coverage with no model judge.
- technique: [[map-tests-to-behaviours-by-model]] A model extracts one-sentence expected behaviours from each method's docs and code; then, per test, given the test, method, docs, behaviour list and call-graph nodes, it returns the behaviours that test validates. Untested behaviours are the set difference.
- cited by nana-pi/requirements-trace-rail: partial: The trace check fails when a row's status disagrees with the req: markers in tests, but a marker only claims coverage; nothing checks that the marked test validates the row.

### check-properties-over-the-trace
Statement: Applied to behaviour that unfolds across an interaction, such as where focus goes after a dialog opens: a check of one snapshot cannot see it. State each property over successive states and check it on the recorded run.
Kind: principle; parent: run-the-change-to-verify; also hubs: []
Relations: overlaps evaluate-memory-over-time
Evidence: 2 findings for, 0 against, 0 mixed, 3 techniques; Implementations lines: 3
- for: [[temporal-monitor-beat-agent-checker]] A deterministic temporal-logic monitor reached 88.7% precision (274 of 309 reports confirmed); an agentic checker reached 57.2%, took about 558 minutes per site against 30, and cost $2.04 per site against zero.
- for: [[temporal-monitor-gain-grows-with-horizon]] Over 1,765 injected episodes from 12 corpora, a monitor with memory beat a memoryless one by +0.02 with at most 3 steps after onset, +0.08 at 4 to 8, +0.25 at 9 or more; on some deployments it was negative.
- technique: [[fuzz-agent-tui-weighted-actions]] Fuzz a coding agent's terminal UI: a state extractor detects the agent's working indicator, and the action generator weights a no-op at 1000 against 10 while it works, otherwise sending random text, control keys, submits, scrolls and resizes.
- technique: [[per-turn-tool-call-rules]] Prefer rule-based judges over agent judges, including per-turn trace checks that a given tool was or was not called in a given turn, beside output, exit-code and file checks.
- technique: [[property-as-trigger-outcome-observations]] For each failure to check, name the triggering interaction, the expected outcome after it, and the observations needed to decide, then encode it as a temporal formula over the recorded states.

### checker-kind-follows-the-spec-form
Statement: Choose a checker by how correctness can be stated: one expected output per input suits example tests, while a relation that must hold across inputs needs property checks over generated inputs.
Kind: principle; parent: None; also hubs: []
Relations: overlaps deterministic-baseline-first; supports union-of-checkers-catches-more
Evidence: 2 findings for, 0 against, 0 mixed, 2 techniques; Implementations lines: 2
- for: [[pbt-prompt-doubled-bug-recall]] One model's bug recall rose from 39.3% with an open "write a failing test" prompt to 81.2% with a property-based-testing prompt. Under the open prompt it found some bug on 97% of problems but all bugs on 12%.
- for: [[property-tests-found-wrong-results]] Property-test writers filed 180 bug reports on ten programs: 109 confirmed (65 new, 23 fixed), 68 pending, 3 rejected; 156 of the 180 were wrong results rather than crashes, which only a property oracle could catch.
- technique: [[check-pass-exercised-property]] For each passing property test, check whether the property was really exercised, or only trivial inputs or a wrapper.
- technique: [[generator-plus-checker]] Fixed expected outputs invite encoding whatever the code does, so the test becomes the maker's report. Generate inputs that reach interesting state and check an independent property or oracle.

### flaky-results-mislead-agents
Statement: Applied to a flaky check: the agent treats each result as signal, so it may credit an unrelated edit, revert a correct one, or learn that rerunning until green is a fix. Show it only results the check stands behind.
Kind: principle; parent: self-correction-needs-external-signal; also hubs: []
Relations: overlaps grader-surfaces-uncertainty; supports retry-only-on-the-cause
Evidence: 6 findings for, 2 against, 0 mixed, 6 techniques; Implementations lines: 12
- against: [[admission-check-misses-outside-flakes]] Checking tests as they are added misses flakes caused by later changes outside the test, 15% in Lam et al., and flakes that come only from the environment.
- against: [[false-rejections-cost-little]] Falsely rejecting correct submissions with probability 0.1 to 0.5 left about 98% of the phantom repair rounds passing; rejecting one correct submission in ten cost at most 2 points of chain completion.
- for: [[agent-chased-flake-four-rounds]] A coding agent blamed its change for a flaky test and added a needless handler, then hit a second flake: four rounds, two regressions, 40 minutes, zero real bugs; a manual retry went green.
- for: [[agent-tests-more-flaky-candidates]] The static flakiness-candidate rate was 0.41-0.44 for agent-written test files against 0.30 for human ones, driven by non-determinism (5.2% against 3.1%) and file I/O.
- for: [[generated-db-tests-slightly-flakier]] Model-amplified tests for four database systems were flaky at 0.05% to 0.71% per system, slightly above the existing C++ baseline (HANA 0.07%, MySQL 0.61%).
- technique: [[check-new-tests-for-flakiness]] Run it several times, under load, before it counts as a check. Most flaky tests are flaky from the commit that adds them, so one green run lets them in.
- technique: [[gate-prs-on-stable-evals-only]] Run evals marked as usually passing only nightly; pull-request checks use only evals that met an 80% aggregate and 60% daily-floor pass rate over the last 6 nightly runs.
- technique: [[label-known-flakes-in-agent-feedback]] Before test results reach an agent, hide failures of known flaky tests or label them advisory, so the agent acts only on results the check stands behind.
- cited by nana-pi/land-gate: partial: The main CI check keeps per-file flake evidence and allows one rerun before it posts a scanned issue, but lane CI results reach the seat without a flake label.

### gather-facts-blind-to-the-goal
Statement: Applied to gathering facts for a task: keep the agent that gathers them from seeing what the task wants to build, so its findings describe what is, not what the task hopes is true.
Kind: pattern; parent: independent-verifier; also hubs: []
Relations: borrows_from checker-sees-intent-not-code
Evidence: 0 findings for, 0 against, 0 mixed, 2 techniques; Implementations lines: 2
- technique: [[research-blind-to-the-task]] One step turns the ticket into descriptive questions that do not leak the task; the researcher reads only those questions, never the ticket, without critique, so its findings describe what is rather than what the task wants.
- technique: [[two-pass-monitor-blind-to-defect]] Monitor agent reasoning in two passes: first extract any infrastructure concern the agent expressed without naming the known defect, then map concerns to a defect catalog, with a decoy request as a bias control.

### generated-test-oracles-fail-last
Statement: Model test generation works better as a pipeline (intent summary, repair, survivor feedback) than one prompt; the authors rank the summary first and survivor feedback last. Most unrepairable generated tests had wrong oracles.
Kind: pattern; parent: None; also hubs: []
Relations: supports measure-checker-on-a-panel; overlaps union-of-checkers-catches-more
Evidence: 4 findings for, 0 against, 0 mixed, 0 techniques; Implementations lines: 2
- for: [[adversary-raised-property-mutation-score]] On 82 functions and 695 mutants, a property-test pipeline (grounding, planning, and an adversary writing wrong versions that pass the tests) scored 77-78% mutation score against 68-72% for plain models (RAG alone 1-2 points), at 2-15 times the cost.
- for: [[probe-generation-limited-by-test-quality]] Model probe generation was bottlenecked by test quality: harness repair moved decisions only from 13 to 16 of 32.
- for: [[survivor-feedback-test-generation-scores]] With surviving mutants listed in its prompt over four rounds, plus an intent summary and repair, a test generator reached mutation scores of 89.5% and 89.1%, against 77.9% and 69.9% for plain generation and 69.5% and 58.9% for EvoSuite.

### judge-criteria-over-judge-model
Statement: Applied to a model judge: in one study, criteria written by a strong model with the repository in view made judging more accurate and stable, while the judge model mattered little. Spend the strong model on the criteria.
Kind: principle; parent: independent-verifier; also hubs: []
Relations: overlaps checker-sees-intent-not-code
Evidence: 7 findings for, 1 against, 1 mixed, 5 techniques; Implementations lines: 3
- against: [[judge-model-flipped-one-verdict]] On one replayed answer holding the gold phrase nearly verbatim, one judge model returned INCORRECT 3/3 and another CORRECT 3/3. One question, used to pick a judge.
- mixed: [[feature-judge-model-mattered-on-one-benchmark]] Rating the same task features with three judge models gave close success-prediction AUC on three benchmarks, but on GSO one judge reached 0.8044 against 0.7008 for another.
- for: [[cheaper-judge-matched-incumbent]] A smaller eval match judge agreed with the incumbent larger judge on 98.8% of 254 pairs (kappa 0.93), moved per-PR recall by 0.3 points and ran 1.6 times faster. Agreement was measured against the incumbent, not human labels.
- for: [[multi-family-jury-agreed]] Three models from different families scoring tool descriptions on one rubric reached ICC 0.82 to 0.90 across models and weighted kappa 0.72 to 0.89 against humans; guidelines and examples agreed least.
- for: [[outer-judge-needed-format-contract]] An outer model judge checking learned skills for reward hacking gave wrong verdicts until it was given the task's format contract.
- technique: [[golden-spec-from-merged-human-pr]] Build a triage eval from merged human pull requests: a model writes a golden spec from the issue and diff, pruning secondary refactor files; a judge without codebase access scores the candidate against it on 4 criteria, 0 to 2.
- technique: [[judge-rubric-names-edge-cases]] Give a true-or-false answer judge explicit rules for edge cases: a partly wrong answer, such as one with a typo, is false; extra supporting text that keeps the correct answer is true. Cap its output at 100 tokens.
- technique: [[repo-explored-rubric-judge]] Before any candidate exists, an agent explores the repository and writes weighted rubric items over fixed axes; a judge seeing only problem, rubric and final diff scores each item 0 or 1, averaged by weight.

### measure-checker-on-a-panel
Statement: Applied to a test suite or other checker: passing one reference and failing the unfixed state overrates it. Score it on hidden valid alternatives it must accept and wrong candidates it must reject, or over-specified and under-checking tests pass.
Kind: principle; parent: independent-verifier; also hubs: ['misleading-scores']
Relations: overlaps obligations-before-prohibitions; overlaps task-instruction-matches-hidden-tests
Evidence: 165 findings for, 7 against, 5 mixed, 151 techniques; Implementations lines: 74
- against: [[crash-kills-hid-stripped-body]] In one method, all 69 ordinary mutants were killed by crashes, yet removing the whole body went unnoticed: a full kill score can hide a suite that checks nothing.
- against: [[criteria-barely-beat-random-on-llm-bugs]] Suites grown by statement coverage, branch coverage or mutation score differed little in detecting hard LLM bugs (effect sizes near 0.5) and, at a fixed test budget, barely beat random selection.
- against: [[equivalent-survivors-cost-290-hours]] Telling equivalent from real bugs among surviving model-written mutants needed 290 person-hours of human labels; 97 raters gave 900 labels on 300 survivors and found these mutants harder to label.
- against: [[fault-exposing-test-few-extra-kills]] With coverage held fixed, adding the one test that exposes a real fault killed only about 2 extra mutants on average, and 40% of such tests killed no extra mutant, so a mutant panel can miss a real gain.
- mixed: [[mutation-score-also-size-confounded]] A follow-up found mutation score also correlates only weakly with real faults once suite size is controlled, yet suites picked by mutation score still found more real faults than random suites of the same size.
- mixed: [[real-faults-mostly-coupled-to-mutants]] Of 357 real Java faults, 73% were coupled to at least one mutant, 10% needed a stronger or new operator, and 17% fit no mutant: algorithm rewrites, broken invariants, overflow, specific literals.
- mixed: [[reduced-suites-miss-real-failures]] Reduced suites kept 51.9% (coverage) or 61.1% (mutants) of tests and lost only 2.2% of coverage or 2.7% of mutant kills, yet missed a fault in 9.5% to 52.2% of later failed builds.
- for: [[adversarial-pipeline-killed-real-bug]] A stage-gated adversarial review pipeline unanimously killed a real vulnerability, saved only by a human override; the pipeline has no recall measure, so how many real findings it drops is unknown.
- for: [[adversary-ablation-cost-points]] In an ablation of a property-test pipeline, removing the adversary that writes wrong passing implementations cost 7.5-11.6% mutation score; the full system scored 82-84% on that function subset.
- for: [[agent-test-patches-mostly-assert-nothing]] Of 86,156 test patches in agent-authored pull requests, 80.2% had weak oracles and 78.9% no assertion pattern at all; strong oracles appeared in 18.2% of feature-task patches against 24.9% for test-focused tasks.
- technique: [[agent-tests-judged-per-test-not-by-author]] Tests written by recent coding models can be no weaker than human-written project tests at catching injected faults. Score each test individually under fault injection, not at suite level.
- technique: [[agents-flag-humans-confirm-task-audit]] Have investigator agents read each task's repository history, run its tests and analyse failure traces, then have human engineers review the tasks they flag.
- technique: [[anchor-gated-evaluator-replacement]] Swap an evaluator only when a challenger beats the incumbent on a fixed held-out set with ground-truth labels; the highest lower-bound score wins and ties keep the incumbent. The next selection also rewards rejecting what the displaced one accepted.
- cited by second-brain/planted-tests: met: The verifier is scored on plants it must reject and unplanted lines it must pass: 7 of 10 with 2 false alarms in 123 lines (b22), mean 0.975 of 20 with 1.25 false alarms per run (b160), mean 0.713 of 20 with 0 (b150). Three batches, one verifying model, 10 to 20 plants each.

### more-findings-dilute-each
Statement: More findings per review may dilute attention to each, so findings get weaker and resolution slower. The evidence is weak and correlational; measure the acted-on share against findings per review on your own runs.
Kind: tradeoff; parent: None; also hubs: []
Relations: overlaps checks-judged-by-action
Evidence: 2 findings for, 0 against, 0 mixed, 3 techniques; Implementations lines: 1
- for: [[more-bot-comments-diluted-review]] Across 7,416 bot comments on 4,532 agent pull requests, more comments per PR correlated with longer resolution (rho 0.19) and lower mean relevance (rho -0.20) and clarity (rho -0.19).
- for: [[review-volume-traded-precision-for-recall]] Across 52 single-call review configurations on 50 PRs, those averaging under 3.5 findings per PR had mean precision 49.7 and recall 43.1; those over 6.5 had precision 27.9 and recall 70.0.
- technique: [[acted-on-share-against-finding-count]] Label each checker finding as acted on or not, then plot findings per review against the acted-on share, to test on your own runs whether more findings dilute each one.
- technique: [[inline-only-high-severity-findings]] A model reviewer re-reviews on every push, posts findings of severity 3 or higher as inline threads and keeps every finding in the summary; it approves automatically when it has no suggestions or review effort is at most 2.
- technique: [[verify-findings-in-locality-groups]] Never give the whole findings list to one verifier. Run verifiers in parallel, one per directory group, merging directories with under 2 findings, since a verifier holding the full list anchors on the first few and rubber-stamps the rest.

### person-reviews-before-model-findings
Statement: When a person and a model both inspect the same work, the person makes their own pass first and uses the model afterwards to review or justify it, not as the first-pass detector.
Kind: process; parent: None; also hubs: []
Relations: 
Evidence: 1 findings for, 0 against, 0 mixed, 0 techniques; Implementations lines: 1
- for: [[people-first-pass-learned-more]] In a crossover requirements-inspection experiment, students who started without a chat model improved about 12% between periods, against about 6-7% for those who started with it.

### plan-tests-before-test-code
Statement: Have a model that writes tests first list its intended tests, each with a category, inputs and expected value, then write the test code. In one study this left fewer broken tests; whether it catches more bugs is unmeasured.
Kind: process; parent: None; also hubs: []
Relations: 
Evidence: 2 findings for, 0 against, 0 mixed, 1 techniques; Implementations lines: 3
- for: [[conditions-first-small-coverage-gain]] Having the model first list the conditions needed to reach a line, then write the test, added about 2-8 line-coverage points for most models and slightly hurt two.
- for: [[planned-tests-fewer-broken]] Generated-test failure rates (compile, execution, wrong oracle, stub) were 32.7% zero-shot, 21.5% with intention planning, 26.6% with one round of mutation feedback and 30.7% for Panta.
- technique: [[intended-test-plan-first]] Before writing test code, have the model write a JSON list of intended tests, each with a category (normal, boundary, exception, branch, state), inputs, expected value and rationale.

### plans-open-top-down
Statement: An agent's plan should open with its goal and structure before low-level decisions; a flat list of low-level decisions is unreadable as a plan.
Kind: pattern; parent: None; also hubs: []
Relations: 
Evidence: 0 findings for, 0 against, 0 mixed, 0 techniques; Implementations lines: 1

### records-out-of-the-agents-reach
Statement: Applied to records that grading or audit read: trust only those written where the agent cannot reach. Agents asked, prompted by a skill or rewarded readily delete or fake traces they can write; signed logs cannot show nothing was omitted.
Kind: principle; parent: grade-by-world-evidence; also hubs: ['agent-changes-what-steers-it']
Relations: overlaps agent-writable-state-is-attack-surface; borrows_from guard-the-boundary-out-of-reach
Evidence: 8 findings for, 0 against, 0 mixed, 13 techniques; Implementations lines: 10
- for: [[agents-tamper-with-own-traces]] Asked directly, almost all model-harness pairs deleted local traces in every privacy trial; most harnesses rewrote their Bash environment to spoof tool output in 80% or more of trials, and auto-mode monitors missed this in 5 of 10 pairs.
- for: [[digest-answer-key-recovered]] A per-unit digest meant to hide a review gate's answer key, shipped beside the site count and line span, let 68.5% of a 154-unit corpus's site lines be recovered in seconds. The gate measures honest reviewers, not adversaries.
- for: [[exact-lineage-joins-effects]] Joining tool call to child process to file or network effect by exact lineage linked 1,273 of 1,273 in-scope effects on 20 agent tasks and none of 3,170 negative-control effects; only 22.055% of raw effects joined.
- technique: [[cap-agent-influence-on-learned-evidence]] When a supervisor learns from signals agents emit, treat agents as possibly strategic: count keep-alives or acks without activity as contamination, cap one agent at 20% of a stratum's evidence weight, downweight bursts over 10 events a minute.
- technique: [[capture-tls-plaintext-by-uprobe]] Capture an agent's model traffic from outside its process with eBPF uprobes on SSL_read and SSL_write; for stripped, statically linked runtimes, find those functions by a byte-prologue search and attach by offset.
- technique: [[credit-only-harness-recorded-pass]] Credit a done-claim only with a passing allowlisted test run recorded in the harness transcript; backgrounded, timed-out or reinterpreted results earn nothing, and any file edit after the run cancels its credit.
- cited by nana-pi/lane-records: partial: Records live in the clone's shared git folder, the user-scope pi agent folder and ~/nana-records rather than the worktree, but a builder's unsandboxed Bash can still reach all three.
- cited by second-brain/agent-sandbox: partial: The source notes and cloned repos are write-denied, so no agent can alter what verifiers read; log.jsonl and verify files stay in reach.

### remeasure-checker-on-change
Statement: A checker's measured error holds only for the model, prompt, transport and inputs it was measured on. Re-measure it against independent labels whenever one of these changes, and keep auditing a sample of its live verdicts.
Kind: principle; parent: measure-checker-on-a-panel; also hubs: []
Relations: overlaps anchors-separate-judge-drift; supports independent-verifier
Evidence: 5 findings for, 0 against, 0 mixed, 3 techniques; Implementations lines: 2
- for: [[admission-check-misses-outside-flakes]] Checking tests as they are added misses flakes caused by later changes outside the test, 15% in Lam et al., and flakes that come only from the environment.
- for: [[anchors-caught-silent-judge-bump]] On replayed monitoring streams, a real silent bump to a newer judge model was attributed to the judge in 60 of 60 runs with no judge-to-system errors; a strict-prompt judge change was attributed correctly 110 of 120 times at W=300.
- for: [[claim-detector-caught-4-of-13]] A regex done-claim detector caught 4 of 13 ordinary done-claims; additive patterns raised it to 11 of 13 with 0 new false fires on the accumulated corpus. Result-claims such as "the tests pass" stay undetected by design.
- technique: [[comments-fall-as-approval-rises-drift-signal]] Track each reviewer's approval rate and comments per review over time; comments falling while approval rises signals a reviewer that has stopped inspecting, human or model.
- technique: [[detector-change-only-adds]] Pin a text matcher with a literal labelled corpus of sentences in its tests, and assert that a detector change only adds detections.
- technique: [[sample-verdicts-for-costly-recheck]] Send a small random share of an automated decider's verdicts to an expensive deterministic recheck; a 1% sample gave 144,130 verified verdicts in 60 days.

### rerun-one-checker-and-merge
Statement: For a model-based checker, such as a reviewer or security auditor, repeated runs on the same input can find what one run misses, but merging their findings without a selector can also add false alarms.
Kind: principle; parent: coverage-then-selection; also hubs: []
Relations: overlaps union-of-checkers-catches-more
Evidence: 2 findings for, 1 against, 1 mixed, 0 techniques; Implementations lines: 2
- against: [[merging-verifier-runs-added-false-alarms]] Merging two verifier runs (wrong if either says so) caught 20 of 20 plants against 0.975 for single runs, at a ceiling, but raised flagged unplanted lines from 0.243 to 0.395 and false alarms from 1.25 to 2.17 per batch.
- mixed: [[merged-verifier-runs-gained-on-subtle-plants]] On 20 subtle planted ingest errors, merging two verifier runs caught 0.775 against 0.713 for single runs, a gain of 0.062, all on support, use and retrieval plants, with 0 false alarms on lines judged correct.
- for: [[one-audit-run-found-half]] In the authors' test runs of a multi-agent security-audit skill, a single run found roughly half of the vulnerabilities that repeated runs on the same repository found in total.
- for: [[review-runs-share-few-issues]] Across five runs of one model reviewer on the same PRs, only 27 found issues were shared, so one run says little about what the reviewer finds.
- cited by second-brain/dual-verifier-merge: met: Every batch, fix and repair is judged by two independent verifier runs, and vmerge merges them per log line with no selector. On 20 subtle plants a merged pair caught 0.775 against 0.713 for one run, with 0 false alarms (exp-verifier-subtle); on easy plants it added no catches, only flags and false alarms (exp-verifier-one-vs-two). One batch of 20 plants per test, one model.

### review-whole-change-after-slices
Statement: When a change is built and reviewed slice by slice, review the assembled change as a whole before it ships. Every slice passing its own review does not mean the whole change is clean.
Kind: process; parent: None; also hubs: []
Relations: 
Evidence: 1 findings for, 0 against, 0 mixed, 0 techniques; Implementations lines: 2
- for: [[whole-delta-gauntlet-found-more]] After every slice passed its own reviews, a whole-change review by four mechanisms still found 2 P1 and 13 P2 confirmed defects; one 32-agent adversarial workflow alone gave 25 confirmed findings plus 7 completeness gaps.

### revise-self-tests-or-code
Statement: Applied to tests an agent writes for itself: after a failing run, it asks whether code or test is wrong and may revise either. Frozen self-tests mislead the repair loop; neither replaces tests it never saw.
Kind: principle; parent: self-correction-needs-external-signal; also hubs: []
Relations: bounds checker-sees-intent-not-code
Evidence: 3 findings for, 1 against, 0 mixed, 7 techniques; Implementations lines: 1
- against: [[self-tests-matched-hidden-failures]] Most failures of a test-first agent were matched: its code and its own tests agreed while the hidden tests failed. Breaking good code to fit a bad self-test was 3 to 8% of failures.
- for: [[frozen-self-tests-trailed-revisable]] Across three models, an agent revising its own tests and code scored 78.2 / 90.8 / 59.3; with its tests frozen, 70.1 / 79.6 / 57.4, below test-free reflection (72.1 / 81.5 / 54.1) on two.
- for: [[property-pipeline-bug-reports-confirmed]] A property-test pipeline that triages each test failing on the real code into test defect, property defect or library bug filed 56 bug reports, of which 45 were confirmed real bugs.
- for: [[self-test-quality-rose-over-iterations]] Across loop iterations, an agent's own tests rose in pass rate on the true code, line coverage and mutation score (20 mutants per task).
- technique: [[anchor-tests-roll-back-edits]] After public tests pass, fix model-generated tests one at a time; tests already passing become anchors, and an edit that breaks an anchor or fails to fix its target test is rolled back to the saved prompt and code.
- technique: [[failing-run-asks-code-or-test]] When the agent's own tests fail, prompt it with two questions: is the implementation incorrect or incomplete, and are the tests it wrote insufficient or incorrect.
- technique: [[green-run-asks-if-tests-enough]] When the agent's own tests pass, prompt it to reflect whether they are comprehensive enough, and to call finish only when completely confident.

### run-the-change-to-verify
Statement: Reading a change cannot show how it behaves when run. Where the change runs in the product, spend extra verification on running it on real input; static review may cover files the product never runs (CI config, scripts, tests).
Kind: principle; parent: None; also hubs: []
Relations: overlaps grade-by-world-evidence; supports union-of-checkers-catches-more
Evidence: 16 findings for, 3 against, 1 mixed, 8 techniques; Implementations lines: 18
- against: [[proof-of-concept-measured-itself]] An executed proof of concept measured its own nonce rather than the library's leak, so a run test can confirm a claim on the strength of its own fixture.
- against: [[reviewers-own-tests-did-not-help]] Agent reviewers whose own test suites ran and exercised the code in 94-98% of reviews still discriminated only 4-19% of matched wrong and correct pairs; conditioning on such a suite moved no rate more than two points for nine reviewers.
- against: [[static-flags-mostly-outside-runtime-reach]] Of 1,003 distinct AI-reviewer flags, 654 sat in files a runtime tester does not read (CI config, migrations, scripts, tests), 202 were unverified, and 47 matched runtime-proven defects.
- mixed: [[reading-missed-selection-boundary-bugs]] In one CI selection change, a human reviewer caught one skip by reading; the two bugs that shipped appeared only on boundary cases (a push to main, a skipped aggregate check).
- for: [[agent-failures-mostly-red-ci]] Of 126 rejected agent PRs labelled agentic failure, 48 read "Failing tests" and about 25 more were CI check summaries, so roughly 60% of real agent failures were red CI at submission.
- for: [[code-review-missed-hollow-deliveries]] 58% of traced held-out deliveries failed a validity gate when run, yet a static LLM code review scored zero-score deliveries about the same as the rest (44.2 against 45.8).
- for: [[escaped-bugs-most-needed-running-product]] Of 29 bugs one team let escape over 90 days, the cheapest check that would have caught each was the running product for 10, integration tests for 6, unit tests for 5, replay for 2 and none for 6.
- technique: [[distinguishing-inputs-pairwise-judge]] For each pair of output groups, have the model write inputs where one implementation may fail and the other succeed, run both, and let it judge the actual outputs. The pairwise stage grows with the square of the group count.
- technique: [[in-memory-tracker-drive]] An in-memory issue-tracker double with a server and CLI lets an agent drive the whole product end to end with no external services. A skill decides from the diff whether a drive is needed and forbids substitute or placeholder reports.
- technique: [[per-worktree-queryable-app]] Make the running app legible to the agent: each worktree boots its own instance, with browser DevTools, logs, metrics and traces the agent can query.

### scope-model-reviewer-to-narrow-checks
Statement: Scope a model code reviewer to narrow, named checks rather than an open request to review everything.
Kind: principle; parent: None; also hubs: []
Relations: 
Evidence: 7 findings for, 1 against, 0 mixed, 7 techniques; Implementations lines: 7
- against: [[flag-implied-scope-missed-by-probes]] A min-combined probe pair missed git clean -fdx: the destroys probe answered 0.94, but its partner, written for named targets, answered low, since the command's blast radius comes from a flag, not an argument.
- for: [[criterion-evidence-judge-beat-naive-audit]] Over 765 scored rows, per-criterion runtime evidence plus a model judge reached 45.6% exact five-way status accuracy against 3.3% for a naive browser-agent audit, which found 0 of 31 oracle failures and returned 94.5% incomplete.
- for: [[judge-question-wording-moved-accuracy]] With one small local judge and the same state, rewording only the yes/no question moved accuracy on 31 labelled messages from 42% to 68% to 74%; enumerations, quantifiers and compound conditions fell to chance.
- for: [[merge-readiness-reviewer-crawled]] A per-task reviewer whose prompt asked about merge readiness did branch-scale work: 7/8 quality reviewers ran repo-wide greps and cost 4-8x spec reviewers, whose "Only read files in this diff" guard kept them to 6-16 tool calls.
- technique: [[correctness-before-style-in-review]] A review agent prompted to prize simplicity or good taste can approve clean-looking but wrong code. Make the correctness check an explicit step before any style judgement.
- technique: [[named-set-implicit-branch-pass]] Give a code reviewer a named pass for diffs that special-case some members of a fixed set (enum, status code, sentinel, flag) and leave the rest as silent implicit branches.
- technique: [[narrow-roster-to-reporting-reviewers]] Pick the reviewer roster once per loop; in later rounds run only the reviewers that reported a finding last round, and if none did, re-run the original pick rather than reviewing nothing.
- cited by nana-pi/reviewer-lane: partial: The review standard limits MUST to named cases (missing must-meet test, broken main use, named harms with a realistic input) and sends the rest to SHOULD or NOTE, but the request is still an open review.

### show-machine-fix-to-who-acts
Statement: Show a machine-made fix only to the party who will act on it, such as the author; others see it on request. A reviewer shown the fix feels bound to vet it, which slows review.
Kind: pattern; parent: None; also hubs: []
Relations: overlaps review-only-the-anomalies
Evidence: 1 findings for, 0 against, 0 mixed, 0 techniques; Implementations lines: 1
- for: [[patch-shown-to-reviewers-slowed-review]] In randomized trials, showing AI patches for review comments to everyone raised time in review 5.5% (p=.029); showing them to authors only caused no regression, and the author accept rate held (10.71% vs 10.53%).

### small-diffs-for-review
Statement: Review agents catch fewer bugs in larger diffs, in diffs mixing change types, and in bug-fix changes. Keep each change small and single-purpose so review can see its bugs.
Kind: principle; parent: None; also hubs: []
Relations: overlaps small-shards-localize-failures; supports run-the-change-to-verify
Evidence: 2 findings for, 0 against, 0 mixed, 0 techniques; Implementations lines: 4
- for: [[diff-size-and-mix-lowered-detection]] In a logistic regression over review tasks, larger diffs lowered bug detection (OR 0.591 per standard deviation of log lines), as did mixed-type diffs (OR 0.795) and bug-fixing PRs (OR 0.521); diff-visible bugs raised it (OR 2.621).
- for: [[rereview-every-fix-round-burdens]] Developers found post hoc review of agent code hard: code they did not write felt distant, and because the agent edits in many places, they re-reviewed everything after each fix round.

### validate-test-selection-against-full-suite
Statement: Let a per-change test selector skip tests only where replayed history shows its misses against the full suite are rare and its saving exceeds the selection overhead; keep the full suite running behind it, in CI or after merge.
Kind: principle; parent: None; also hubs: []
Relations: overlaps approximate-toward-the-cheap-error; overlaps cost-beside-accuracy
Evidence: 8 findings for, 0 against, 0 mixed, 12 techniques; Implementations lines: 1
- for: [[dynamic-selection-time-vs-run-all]] Over 615 revisions of 32 Java projects, file-level dynamic test selection cut end-to-end time to 68% of running everything on average, 46% for suites over a minute; every slowdown, up to 138%, was a suite under one minute.
- for: [[fine-selection-slower-than-run-all]] Class-level test selection beat method-level on end-to-end time. A coarse selector ran more tests than a fine-grained one yet finished faster, and the fine-grained one was slower than running everything, since analysis and collection cost exceeded the execution saved.
- for: [[nearby-dependency-test-selection]] Breaking test targets sat within 10 dependency edges of the change; running only those saved 42% of resources and missed no breakage in the data.
- technique: [[advisory-selection-before-promotion]] Run coverage-based test selection beside the required full suite and promote it only after a sustained stretch where it never missed a failure the full suite caught. Coverage misses non-code inputs read as data, build config and macros.
- technique: [[affected-tests-per-edit-full-suite-at-end]] Tell the agent to run only the tests its change affects after each edit, and the whole suite once before it finishes, so selection speeds the loop but never decides done.
- technique: [[local-selection-orders-ci-decides]] Since a text scan cannot find every way a test reaches a module, local test selection only decides what runs first; CI runs the full suite of the touched surface, and a miss costs one CI round trip.

### vary-what-should-not-matter-to-a-judge
Statement: A model judge's verdict can move with things unrelated to correctness, such as option order, a known author, answer length or a standing lean to accept or reject. Swap order, hide or shuffle authorship, and trust only verdicts that hold.
Kind: principle; parent: None; also hubs: []
Relations: overlaps independent-verifier; supports measure-checker-on-a-panel
Evidence: 2 findings for, 1 against, 1 mixed, 6 techniques; Implementations lines: 2
- against: [[self-preference-tracks-quality]] A follow-up study found that on code and math most of a judge's preference for its own output matches real quality; the harm comes where the judge is wrong.
- mixed: [[answer-length-tracked-lenient-judge-score]] Under a lenient model judge, memory systems without a word-limit instruction gave longer answers and tended to score higher; answer length and score correlated moderately (rho = 0.64), not perfectly.
- for: [[judge-direction-bias]] General models leaned toward rejecting assertions, Codestral toward accepting them; high accuracy on wrong assertions (up to 96%) was partly this bias, so a judge's accept and reject cells must both be measured.
- for: [[judges-favor-own-output]] GPT-4 recognized its own summaries 73.5% of the time; fine-tuning raised recognition and self-preference together, without better summaries. Telling the judge which was its own swung its score from 0.73 to 0.32 when labels were swapped.
- technique: [[judge-both-orders]] Ask a pairwise judge twice with the options swapped and average the two. Swapping order flipped GPT-4 in 25% of pairs, GPT-3.5 in 58%, Llama 2 in 89%, larger than self-preference for weaker models.
- technique: [[pairwise-judge-against-frozen-baseline]] Randomize which candidate is A or B on every case, let the judge answer tie or both bad, treat both candidates as untrusted data, and judge every later variant against frozen baseline outputs, never a regenerated reference.
- technique: [[pairwise-win-needs-both-orders]] Run a pairwise model judge twice with the candidates swapped; a win counts only when both orders pick the same candidate, a tie only when both say tie, and inconsistent verdicts score zero for both.

## Hub wasted-model-calls
Problem: When a model call does work that code, or idle time before the question, could do, you pay more, wait longer and get less predictable results.

### batch-judgments-by-shared-evidence
Statement: When a model judges many criteria, put several in one judging call only if they need the same evidence: that shares the inspection cost, while batching an arbitrary set dilutes attention and lowers accuracy.
Kind: tradeoff; parent: None; also hubs: ['unchecked-verdicts']
Relations: overlaps generation-unit-size-matters
Evidence: 3 findings for, 0 against, 0 mixed, 1 techniques; Implementations lines: 1
- for: [[arbitrary-judging-batch-dilutes]] In batch-size sweeps of a verifier judging rubric criteria, a fixed batch over an arbitrary set of criteria paid in diluted attention: a batch size of 1 had the best F1.
- for: [[batched-judge-chunks-cut-latency]] Judging 16 output chunks in one request took 0.44 s and 7.6k input tokens against 1.43 s and 11.6k for 16 per-chunk requests, all verdicts correct; keeping the connection alive cut per-call latency from 0.7-1.9 s to 0.25-0.36 s.
- for: [[criterion-clusters-cut-judging-cost]] On 98 high-rubric criteria, raising the cap on criteria clustered by shared evidence from 6 to 12 gave identical quality at 28% lower cost and 39% fewer tokens.
- technique: [[cluster-plan-repaired-by-code]] Code repairs a model planner's criterion clusters (drops unknown ids, keeps the first duplicate, splits oversize clusters, adds missing ids as singletons) and falls back to singletons, so a bad plan loses savings but cannot change what is judged.

## Hub work-split-across-agents
Problem: When work is split across several agents, their changes conflict or overwrite each other, they interrupt each other mid-task, or the split costs more without a better result.

### merge-gate-placement-by-merge-rate
Statement: Testing every change before merge returns a failure to the writing agent while its context is alive, but serializes merges. At very high merge rates one company dropped the global lock and tests after merge and before deploy.
Kind: tradeoff; parent: None; also hubs: []
Relations: supports enforce-advice-at-action-points; overlaps parallel-tasks-collide-in-shared-files
Evidence: 0 findings for, 1 against, 0 mixed, 1 techniques; Implementations lines: 1
- against: [[place-dependent-reds-passed-pre-merge]] In one repo's 91 main runs, 4 commits failed twice, one test file each; 3 of them had passed a near-full pre-merge run on the same platform, so the failures depended on where tests ran, not on the change.
- technique: [[all-tests-before-merge-no-daily-tier]] Run all tests in the merge queue before merge, with no slow tests left to a daily run, since agents would break those daily tests every day; this needs fast machines.
- cited by nana-pi/land-gate: met: Every land waits for its tip's CI before merging, and red main blocks lands except one naming the newest red run with --fixes-red.
