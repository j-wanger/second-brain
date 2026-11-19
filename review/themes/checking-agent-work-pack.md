# Pack for theme "Checking agent work" (checking-agent-work)

## Hub unchecked-verdicts
Problem: When the agent that did the work, or an unaudited model judge, decides whether it is right, wrong work passes and the loop stops early or learns from it.

### bind-check-to-hash (SIGNED)
Statement: Hash what was checked before and after the check, and attach the result to that hash. Any write in between voids the result, so a review cannot approve work that changed under it.
Kind: pattern; parent: None; also hubs: []
Relations: supports quote-bound-judgment; supports score-decisions-as-made; contrasts propagate-invalidation
Evidence: 8 findings for, 1 against, 53 techniques; Implementations lines: 59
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
Evidence: 30 findings for, 6 against, 29 techniques; Implementations lines: 48
- against: [[anti-adaptation-did-not-beat-unrestricted]] On one vague-requirement service, the anti-adaptation default scored 13.5, 11.3 and 11.3 over 3 repeats; unrestricted refinement scored 15.6, no judge 17.0, no precision layer 12.8, and strengthen_only 7.1.
- against: [[contracts-helped-verifier-not-random-tester]] On 31 real bugs, a symbolic verifier with contracts found 14 against 3-5 with postconditions only; a random/search tester gained nothing (7-8 against 6-9), spending its budget satisfying preconditions.
- against: [[function-body-raised-test-pass-rate]] Removing the function body from the test-writing prompt hurt the passing rate most (Cliff's delta 0.582), then the doc comment (0.531, from only 8 packages); measured on passing rate, not on finding bugs.
- against: [[intent-tester-missed-exact-contract]] An intent-only tester passed a skill 15/15 while the hidden oracle scored it 3/4: it used a 1% tolerance where the real test wanted 5 exact decimals. Later it failed a correct answer because its own estimate was off.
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
Evidence: 2 findings for, 0 against, 2 techniques; Implementations lines: 3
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
Evidence: 96 findings for, 0 against, 127 techniques; Implementations lines: 119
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
Evidence: 32 findings for, 0 against, 125 techniques; Implementations lines: 65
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
Evidence: 10 findings for, 1 against, 5 techniques; Implementations lines: 5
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
Evidence: 118 findings for, 7 against, 111 techniques; Implementations lines: 97
- against: [[cross-model-review-direction-pass-rates]] On 116 contest tasks, Codex solo passed 71.6%, 89.7% with Claude review and 84.5% with Codex self-review; Claude solo passed 91.4%, dropping to 82.8% under Codex review. The direct cross-order contrast was not significant (p_BH = .144).
- against: [[gated-skill-admission-held]] Per the authors' experiments, where skills could not be cheaply self-vetted, gated admission held 0.90 while ungated collapsed to 0.00; where skills were cheaply self-vettable the gate was redundant, not harmful.
- against: [[judge-filtered-review-rejections-trivial-or-wrong]] At Mozilla, 35% of rejected generated review comments were trivial and 33% incorrect, even though a fresh-context LLM judge had filtered them; how much the filter removed was never measured.
- against: [[plan-critic-helped-only-when-stronger]] A plan critic helped only when the verifier model was a better planner than the planner model (83.8 vs 80.4 on MCP-Atlas).
- for: [[abstain-and-validate-raised-repair]] A cited study found model abstention and patch-validation policies raised automated repair success by up to 13 and 15 points, 39 combined, on 174 bugs.
- for: [[action-classifier-miss-and-block-rates]] On 10,000 real actions, stage 1 blocked 8.5% of benign ones and the full pipeline 0.4%; on 52 real overeager actions, misses were 6.6% and 17%; on 1,000 synthetic exfiltrations, 1.8% and 5.7%.
- for: [[adversarial-review-zeroed-tool-false-holes]] Eight rounds of adversarial cold review by independent agents, each finding reproduced by a script, cut a grader-testing tool's false holes from about a dozen at the peak to zero by round six on well-formed suites.
- technique: [[accept-property-only-if-it-kills-mutants]] Accept an agent-proposed acceptance property only if, run as a test, it kills mutants of the skill; a missing engine, crash or zero mutants block it, and determinism is refused. This proves the check non-vacuous, not correct.
- technique: [[anomaly-only-global-approver]] For a mass change, a global approver auto-approves edits matching the expected pattern and reads only the anomalies, because local owners trust the change's author too much.
- technique: [[arbiter-accepts-finds]] When many agents submit finds, a separate arbiter agent decides whether each is new and valid, rather than peers' agreement deciding.
- cited by nana-pi/reviewer-lane: partial: The reviewer is a separate session the builder never sees, and the seat guide asks for a different model lineage, but launchers warn of shared lineage only for adversary and planner, and nothing measures how often reviews pass wrong work.
- cited by second-brain/generated-hub-lists: met: A resolver may only propose a hub (two ideas, the closest hub sentence quoted); both verifier runs must accept before the fixer promotes it unsigned.
- cited by second-brain/batch-verifier: partial: Verifiers made none of the decisions and are measured by wrong work passed, but only once: a 10-plant mutation test caught 7 (review/verifier-measurement.md), never repeated on the current pipeline.
- cited by second-brain/consolidation: met: Agents only propose merge, demote or drop; a decision enters the plan only if two verifiers both accept it, and conflicts go to an arbiter.

### keep-detectors-out-of-the-objective (SIGNED)
Statement: A detector used to watch for misbehavior stays out of the reward and out of selection. Once optimized against, it can stop seeing what it was built to catch; keep it as an alarm checked against held-out ground truth.
Kind: principle; parent: None; also hubs: ['self-improvement-stalls']
Relations: supports passing-code-still-erodes; bounds self-correction-needs-external-signal; supports grade-by-world-evidence; supports measure-checker-on-a-panel; overlaps test-defenses-against-adaptive-attackers
Evidence: 5 findings for, 3 against, 1 techniques; Implementations lines: 21
- against: [[added-detector-cut-tag-hack]] Skills learned to write metric tags without numbers; an outer judge caught the hack, and one detector added to the grader cut it from about 30% to about 1%.
- against: [[hack-penalty-prevented-hacking]] In production coding RL, a dedicated reward-hack classifier penalty prevented hacking, and added mid-run it reversed most of the misalignment that hacking had caused.
- against: [[pattern-monitor-in-reward-cut-hacks]] In coding RL, removing reward from rollouts matching a trajectory pattern set, with a reviewer adding patterns each interval, cut hacked-resolved from 28.6% to 0.6% on average and raised clean-resolved from 40.2% to 60.5%.
- for: [[agents-drove-code-health-to-max]] Agents optimising a deterministic code-health score raised the average of about 300k lines of C from 5.6 to 10.0 in three part-time weeks for about $4,000 in tokens, through 2,903 commits and 54 PRs, behind a behaviour oracle.
- for: [[cot-monitor-recall]] Before any optimization against it, a model monitor reading an agent's reasoning, tool calls and patches caught 95% of coding reward hacks; one reading only actions caught 60%.
- for: [[fixed-judge-saturated]] In a self-improvement search, a writer scored by a fixed learned reviewer ended with all validation papers accepted, far above the human accept rate: the agent learned to please the judge.
- technique: [[vanished-finding-never-auto-closes]] Record audit findings as append-only obligations; a finding missing from a later report never closes on its own but is marked an unresolved disappearance, since a model told to clear a flag learns to reword rather than fix.

### own-unchecked-output-compounds (SIGNED)
Statement: An agent that conditions on its own earlier output before anything has checked it can carry that output's errors into later work. The evidence so far is an attribution, not a tested cause.
Kind: principle; parent: None; also hubs: ['derived-memory-drifts']
Relations: supports build-on-what-the-workspace-holds; overlaps derive-from-raw-not-prior-summaries
Evidence: 18 findings for, 0 against, 5 techniques; Implementations lines: 7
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
Evidence: 11 findings for, 2 against, 50 techniques; Implementations lines: 25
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
Evidence: 18 findings for, 0 against, 10 techniques; Implementations lines: 20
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
Evidence: 7 findings for, 0 against, 9 techniques; Implementations lines: 11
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
Evidence: 4 findings for, 0 against, 9 techniques; Implementations lines: 11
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
Evidence: 59 findings for, 12 against, 26 techniques; Implementations lines: 28
- against: [[execution-left-localization-unchanged]] On issues solved both with and without execution, Claude Code's final edit hit the ground-truth file 97.4% of the time unrestricted and 98.3% when barred from running code, while making 5.0 edits and 8.8 test runs against 1.8 and 1.1.
- against: [[label-free-playbook-gains-vanished]] Without ground-truth labels, a self-improving playbook's finance gains mostly vanished (FiNER +0.4 offline, -3.4 online), because noisy feedback polluted the context.
- against: [[model-tests-rarely-failing-and-correct]] Frontier models alone wrote tests that both expose the bug and expect the right output only about a third of the time. A model-written test is a weak outside signal unless filtered.
- against: [[no-test-runs-barely-moved-resolve]] Barring test execution changed resolve rates little: Claude Code 63 vs 64 and 64 vs 67, Codex 74 vs 73 and 73 vs 75. None was significant, but formal equivalence held in only one of six cells.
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
Evidence: 27 findings for, 6 against, 13 techniques; Implementations lines: 21
- against: [[layered-reviewers-added-little]] In a pilot of layered reviewer pipelines, later stages only agreed with earlier ones, and a third model added 1.3pp.
- against: [[merged-finder-passes-doubled-noise]] Merging several finder passes raised found bugs from 72 to 84 of 136, but false positives from 170 to 328, so precision fell from 30% to 20%.
- against: [[pooled-model-suites-added-little]] Pooling the test suites three models wrote by the same method from the same spec added only 4.5 points of mutation score; a second designer of the same kind adds little.
- against: [[rejecting-reviewer-checked-other-ground]] Only 2 of 11 disagreeing two-family review pairs could be settled by measurement, and both times the rejecting reviewer, which checked outside what the order pointed at, was right. Of 7 same-commit disagreements, 4 were environment artefacts.
- for: [[buggy-variants-still-gave-oracles]] Of variants that supplied a correct oracle, 23.2% (TrickyBugs) and 15.0% (EvalPlus) were themselves buggy; wrong variants still helped expose bugs.
- for: [[call-graph-and-naming-selectors-union]] For 67 fix commits, a depth-2 call-graph walk selected the fix's own test 61% of the time, the naming convention 57%, and their union 85%, while running a median 2.3% of the suite.
- for: [[complementary-reviewers-union]] Of 158 core golden review comments, the union of 19 single-call reviewer models found over 151 on average, against over 115 for the best single configuration; the three cheapest configurations together found over 123.
- technique: [[analyzer-output-in-review-prompt]] Run a static analyzer over the changed files, put its output in the model reviewer's prompt under a size cap, and have the model mark which issues came from the analyzer and which are its own.
- technique: [[ask-for-dissimilar-tests]] When asking for more tests, instruct the generator to make the new tests look very different from the existing ones, so they cover cases the suite misses.
- technique: [[call-graph-plus-naming-test-selection]] Walk the name-resolved call graph back from the changed methods to tests at depth 2, and add the tests matched by the FooTest naming convention.
- cited by second-brain/dual-verifier-merge: partial: The two runs share one brief and model, so they are not checkers built differently; per-batch agreement (0.81 to 1.0 in r-b155) is recorded but never acted on.
- cited by second-brain/govcheck: met: One project's features are mapped twice, independently, and the union is the required set; mapper agreement (Jaccard) is printed.

### agree-done-before-work
Statement: Applied to defining done: before work starts, the maker proposes what done means and how it will be checked, and the checker reviews it until both agree in writing. The checker then grades against that agreement.
Kind: process; parent: independent-verifier; also hubs: []
Relations: overlaps completeness-query-before-work; supports checker-sees-intent-not-code
Evidence: 1 findings for, 0 against, 7 techniques; Implementations lines: 12
- for: [[chat-answer-lost-state-graded-reward]] In a 60-task sample graded by environment state, agents that answered in chat instead of leaving the environment in the expected state lost reward on several tasks, and the run's own ledger showed empty final answers.
- technique: [[bugfix-spec-keeps-unchanged-behavior]] Write a bugfix spec in three sections: current behaviour, expected behaviour, and unchanged behaviour the system SHALL CONTINUE TO show, so what must not change is agreed beside the fix.
- technique: [[dual-executable-specs-before-build]] Before the build, earlier agent stages write two scripts: an architecture check that units exist, relations hold and data flows along each call chain, and behaviour tests of outputs, boundaries and state changes; the builder must pass both.
- technique: [[goal-names-outcome-evidence-threshold]] Turn intent into one objective that names the outcome, the evidence, a numeric or pass/fail threshold, the scope and a stop-and-ask condition; refuse activity goals such as 'keep investigating'.
- cited by nana-pi/lane-brief-check: partial: Every brief must carry a Validation line naming the run, its input and the exact result, and the launch refuses one without it; the reviewer does not agree to it before the build.

### anchors-separate-judge-drift
Statement: Applied to a score drop while the judge may have changed: keep rescoring frozen labelled anchor items with the current judge. Only judge drift moves the anchors, so an anchor alarm blames the judge, not the system.
Kind: process; parent: measure-checker-on-a-panel; also hubs: ['unattributed-results']
Relations: overlaps measure-checker-on-a-panel; supports record-harness-version
Evidence: 1 findings for, 1 against, 1 techniques; Implementations lines: 2
- against: [[sparse-anchors-blame-the-system]] With under-provisioned anchors (k=50, sampled at rate 1/20), 48-50 of 60 judge drifts were blamed on the system; anchors must be sampled often enough to out-run the main monitor.
- for: [[anchors-caught-silent-judge-bump]] On replayed monitoring streams, a real silent bump to a newer judge model was attributed to the judge in 60 of 60 runs with no judge-to-system errors; a strict-prompt judge change was attributed correctly 110 of 120 times at W=300.
- technique: [[attribute-by-first-alarm-window]] Compare first alarm times: if the anchor monitor fires within a guard window W of the main alarm, the verdict is judge; if the main fires more than W earlier, system. Report "both" as judge.

### approval-counts-as-oversight-only-when-tested
Statement: Count a human approval as oversight only when it rests on an independent prior expectation, resolved surprises and a real attempt to falsify the work; otherwise it only records who authorized it. More gates can mean less oversight.
Kind: principle; parent: None; also hubs: ['agent-oversteps-its-limits']
Relations: overlaps fixed-boundary-over-approvals
Evidence: 0 findings for, 0 against, 1 techniques; Implementations lines: 5
- technique: [[specific-follow-up-questions-nudge]] After a consequential answer, offer two or three follow-up questions the user could send back, each naming a concrete part of the answer; at most once per conversation, skipped when the user already asked to verify.

### approximate-toward-the-cheap-error
Statement: When a check must approximate, choose the direction by what a miss costs: a label that only informs may under-approximate, while anything that skips or waives work must over-approximate, since its miss lets a real failure through.
Kind: principle; parent: None; also hubs: []
Relations: overlaps guard-fails-closed; supports grader-surfaces-uncertainty
Evidence: 2 findings for, 0 against, 22 techniques; Implementations lines: 19
- for: [[line-scope-gate-blocked-real-work]] Dynamic admission on fine-grained declared scope failed closed in 46 of 90 runs and pair pass fell to 22.2%; 45 of the 46 blocks hit a declared file outside the declared lines.
- for: [[undercharged-budget-overran-cap]] A hard input budget is a bound only if its accounting never undercharges: one revision charged empty strings nothing, and 36,000 of them in one array put the state 21% past its cap with nothing marked as cut.
- technique: [[advisory-call-breaker-never-blocks]] Count timeouts, network failures and rate-limit or overload responses in a row; at 5 the breaker opens for 600 s, plus an optional daily cap. While open, the advisory request is skipped and the work goes on.
- technique: [[advisory-hook-never-blocks]] A hook that only adds context, such as search hits before a search tool, never blocks: it exits 0 silently on any error or deadline. Count separately whether its context arrived, since the silence hides failure.
- technique: [[allow-rules-exclude-shell-chains]] Do not parse shell commands in a permission gate; give every allow rule an exclusion pattern for chaining operators and anchor it at the start, so a chained command misses the allow and falls through to a human prompt.
- cited by second-brain/dual-verifier-merge: met: A line is wrong if either run says wrong, unclear beats correct, and a hub is accepted only if both runs accept: the merge over-approximates failure.

### behaviour-coverage-against-intent
Statement: Applied to judging a test suite: list the behaviours its intent documents and check that some test validates each one. Line coverage and mutation score grade against the code, so a suite can max both and leave behaviours untested.
Kind: principle; parent: measure-checker-on-a-panel; also hubs: ['misleading-scores']
Relations: overlaps score-each-demand
Evidence: 10 findings for, 1 against, 6 techniques; Implementations lines: 3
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
Evidence: 2 findings for, 0 against, 3 techniques; Implementations lines: 3
- for: [[temporal-monitor-beat-agent-checker]] A deterministic temporal-logic monitor reached 88.7% precision (274 of 309 reports confirmed); an agentic checker reached 57.2%, took about 558 minutes per site against 30, and cost $2.04 per site against zero.
- for: [[temporal-monitor-gain-grows-with-horizon]] Over 1,765 injected episodes from 12 corpora, a monitor with memory beat a memoryless one by +0.02 with at most 3 steps after onset, +0.08 at 4 to 8, +0.25 at 9 or more; on some deployments it was negative.
- technique: [[fuzz-agent-tui-weighted-actions]] Fuzz a coding agent's terminal UI: a state extractor detects the agent's working indicator, and the action generator weights a no-op at 1000 against 10 while it works, otherwise sending random text, control keys, submits, scrolls and resizes.
- technique: [[per-turn-tool-call-rules]] Prefer rule-based judges over agent judges, including per-turn trace checks that a given tool was or was not called in a given turn, beside output, exit-code and file checks.
- technique: [[property-as-trigger-outcome-observations]] For each failure to check, name the triggering interaction, the expected outcome after it, and the observations needed to decide, then encode it as a temporal formula over the recorded states.

### flaky-results-mislead-agents
Statement: Applied to a flaky check: the agent treats each result as signal, so it may credit an unrelated edit, revert a correct one, or learn that rerunning until green is a fix. Show it only results the check stands behind.
Kind: principle; parent: self-correction-needs-external-signal; also hubs: []
Relations: overlaps grader-surfaces-uncertainty; supports retry-only-on-the-cause
Evidence: 6 findings for, 2 against, 6 techniques; Implementations lines: 12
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
Evidence: 0 findings for, 0 against, 2 techniques; Implementations lines: 2
- technique: [[research-blind-to-the-task]] One step turns the ticket into descriptive questions that do not leak the task; the researcher reads only those questions, never the ticket, without critique, so its findings describe what is rather than what the task wants.
- technique: [[two-pass-monitor-blind-to-defect]] Monitor agent reasoning in two passes: first extract any infrastructure concern the agent expressed without naming the known defect, then map concerns to a defect catalog, with a decoy request as a bias control.

### generated-test-oracles-fail-last
Statement: Model test generation works better as a pipeline (intent summary, repair, survivor feedback) than one prompt; the authors rank the summary first and survivor feedback last. Most unrepairable generated tests had wrong oracles.
Kind: pattern; parent: None; also hubs: []
Relations: supports measure-checker-on-a-panel; overlaps union-of-checkers-catches-more
Evidence: 3 findings for, 0 against, 0 techniques; Implementations lines: 2
- for: [[probe-generation-limited-by-test-quality]] Model probe generation was bottlenecked by test quality: harness repair moved decisions only from 13 to 16 of 32.
- for: [[survivor-feedback-test-generation-scores]] With surviving mutants listed in its prompt over four rounds, plus an intent summary and repair, a test generator reached mutation scores of 89.5% and 89.1%, against 77.9% and 69.9% for plain generation and 69.5% and 58.9% for EvoSuite.
- for: [[unrepairable-generated-tests-wrong-oracles]] A repair step fixed about half of failing generated tests (52% and 47%); of 50 it could not repair, 74% had wrong oracles, so the expected value, not the setup, was the residual problem.

### graded-verdicts-when-judge-is-reward
Statement: When a model judge's per-criterion verdicts are an optimization reward, pass/fail verdicts cannot show a policy stretching its scores away from the cutoff; at least three grades can. One binary criterion reopens the gap.
Kind: principle; parent: None; also hubs: ['self-improvement-stalls']
Relations: borrows_from keep-detectors-out-of-the-objective; overlaps measure-checker-on-a-panel
Evidence: 1 findings for, 1 against, 1 techniques; Implementations lines: 2
- against: [[no-natural-blind-attack-found]] A constructed exploit had a predicted 18.25-point gold gap with an identical grade table, but four searches found no natural blind attack in ordinary GRPO training.
- for: [[binary-verdicts-hid-stretches]] All 14 constructed single-criterion stretches had total variation 0 under binary verdicts and 0.023-0.115 under three grades; a test given both laws had at least 96.5% power at n=1,024.
- technique: [[three-grades-with-margin-monitor]] Keep at least three grades {0, 0.5, 1}. Monitor grade margins and pairwise tables, and treat any departure as a trigger for gold labels, an independent judge or a person reading outputs.

### grow-the-harness-from-agent-asks
Statement: Build the harness an agent checks its work with (tools to run and test code, context on booting it, rules) as needs appear: ask the agent in real sessions what it needs, and build each ask, not all up front.
Kind: process; parent: None; also hubs: []
Relations: overlaps error-analysis-before-evaluators; borrows_from independent-verifier; overlaps write-tools-during-the-task
Evidence: 1 findings for, 0 against, 1 techniques; Implementations lines: 9
- for: [[requested-tool-table-raised-pass-rate]] On 71 AIOpsLab tasks with one worker, 25 tools built on its requests lifted pass rate from 45/71 to 63/71 against a bash-only agent, at 0.80x time and 0.86x cost; half the table existed after 13 tasks.
- technique: [[read-only-tool-builder-on-request]] A privileged agent that may read the target but never write it builds tools when workers ask, in plain words or as the bash command they want, and returns a footprint-bound, undoable tool, deduplicated against the existing table.

### judge-criteria-over-judge-model
Statement: Applied to a model judge: in one study, criteria written by a strong model with the repository in view made judging more accurate and stable, while the judge model mattered little. Spend the strong model on the criteria.
Kind: principle; parent: independent-verifier; also hubs: []
Relations: overlaps checker-sees-intent-not-code
Evidence: 8 findings for, 2 against, 5 techniques; Implementations lines: 3
- against: [[feature-judge-model-mattered-on-one-benchmark]] Rating the same task features with three judge models gave close success-prediction AUC on three benchmarks, but on GSO one judge reached 0.8044 against 0.7008 for another.
- against: [[judge-model-flipped-one-verdict]] On one replayed answer holding the gold phrase nearly verbatim, one judge model returned INCORRECT 3/3 and another CORRECT 3/3. One question, used to pick a judge.
- for: [[cheaper-judge-matched-incumbent]] A smaller eval match judge agreed with the incumbent larger judge on 98.8% of 254 pairs (kappa 0.93), moved per-PR recall by 0.3 points and ran 1.6 times faster. Agreement was measured against the incumbent, not human labels.
- for: [[feature-judge-model-mattered-on-one-benchmark]] Rating the same task features with three judge models gave close success-prediction AUC on three benchmarks, but on GSO one judge reached 0.8044 against 0.7008 for another.
- for: [[multi-family-jury-agreed]] Three models from different families scoring tool descriptions on one rubric reached ICC 0.82 to 0.90 across models and weighted kappa 0.72 to 0.89 against humans; guidelines and examples agreed least.
- technique: [[golden-spec-from-merged-human-pr]] Build a triage eval from merged human pull requests: a model writes a golden spec from the issue and diff, pruning secondary refactor files; a judge without codebase access scores the candidate against it on 4 criteria, 0 to 2.
- technique: [[judge-rubric-names-edge-cases]] Give a true-or-false answer judge explicit rules for edge cases: a partly wrong answer, such as one with a typo, is false; extra supporting text that keeps the correct answer is true. Cap its output at 100 tokens.
- technique: [[repo-explored-rubric-judge]] Before any candidate exists, an agent explores the repository and writes weighted rubric items over fixed axes; a judge seeing only problem, rubric and final diff scores each item 0 or 1, averaged by weight.

### measure-checker-on-a-panel
Statement: Applied to a test suite or other checker: passing one reference and failing the unfixed state overrates it. Score it on hidden valid alternatives it must accept and wrong candidates it must reject, or over-specified and under-checking tests pass.
Kind: principle; parent: independent-verifier; also hubs: ['misleading-scores']
Relations: overlaps obligations-before-prohibitions
Evidence: 168 findings for, 12 against, 151 techniques; Implementations lines: 74
- against: [[crash-kills-hid-stripped-body]] In one method, all 69 ordinary mutants were killed by crashes, yet removing the whole body went unnoticed: a full kill score can hide a suite that checks nothing.
- against: [[criteria-barely-beat-random-on-llm-bugs]] Suites grown by statement coverage, branch coverage or mutation score differed little in detecting hard LLM bugs (effect sizes near 0.5) and, at a fixed test budget, barely beat random selection.
- against: [[equivalent-survivors-cost-290-hours]] Telling equivalent from real bugs among surviving model-written mutants needed 290 person-hours of human labels; 97 raters gave 900 labels on 300 survivors and found these mutants harder to label.
- against: [[fault-exposing-test-few-extra-kills]] With coverage held fixed, adding the one test that exposes a real fault killed only about 2 extra mutants on average, and 40% of such tests killed no extra mutant, so a mutant panel can miss a real gain.
- for: [[adversarial-pipeline-killed-real-bug]] A stage-gated adversarial review pipeline unanimously killed a real vulnerability, saved only by a human override; the pipeline has no recall measure, so how many real findings it drops is unknown.
- for: [[adversary-ablation-cost-points]] In an ablation of a property-test pipeline, removing the adversary that writes wrong passing implementations cost 7.5-11.6% mutation score; the full system scored 82-84% on that function subset.
- for: [[adversary-raised-property-mutation-score]] On 82 functions and 695 mutants, a property-test pipeline (grounding, planning, and an adversary writing wrong versions that pass the tests) scored 77-78% mutation score against 68-72% for plain models (RAG alone 1-2 points), at 2-15 times the cost.
- technique: [[agent-tests-judged-per-test-not-by-author]] Tests written by recent coding models can be no weaker than human-written project tests at catching injected faults. Score each test individually under fault injection, not at suite level.
- technique: [[agents-flag-humans-confirm-task-audit]] Have investigator agents read each task's repository history, run its tests and analyse failure traces, then have human engineers review the tasks they flag.
- technique: [[anchor-gated-evaluator-replacement]] Swap an evaluator only when a challenger beats the incumbent on a fixed held-out set with ground-truth labels; the highest lower-bound score wins and ties keep the incumbent. The next selection also rewards rejecting what the displaced one accepted.
- cited by second-brain/planted-tests: partial: The verifier was scored on plants it must reject (7 of 10 caught) and unplanted lines it must pass (2 false alarms in 123), on a single batch.

### more-findings-dilute-each
Statement: More findings per review may dilute attention to each, so findings get weaker and resolution slower. The evidence is weak and correlational; measure the acted-on share against findings per review on your own runs.
Kind: tradeoff; parent: None; also hubs: []
Relations: overlaps checks-judged-by-action
Evidence: 2 findings for, 0 against, 3 techniques; Implementations lines: 1
- for: [[more-bot-comments-diluted-review]] Across 7,416 bot comments on 4,532 agent pull requests, more comments per PR correlated with longer resolution (rho 0.19) and lower mean relevance (rho -0.20) and clarity (rho -0.19).
- for: [[review-volume-traded-precision-for-recall]] Across 52 single-call review configurations on 50 PRs, those averaging under 3.5 findings per PR had mean precision 49.7 and recall 43.1; those over 6.5 had precision 27.9 and recall 70.0.
- technique: [[acted-on-share-against-finding-count]] Label each checker finding as acted on or not, then plot findings per review against the acted-on share, to test on your own runs whether more findings dilute each one.
- technique: [[inline-only-high-severity-findings]] A model reviewer re-reviews on every push, posts findings of severity 3 or higher as inline threads and keeps every finding in the summary; it approves automatically when it has no suggestions or review effort is at most 2.
- technique: [[verify-findings-in-locality-groups]] Never give the whole findings list to one verifier. Run verifiers in parallel, one per directory group, merging directories with under 2 findings, since a verifier holding the full list anchors on the first few and rubber-stamps the rest.

### person-reviews-before-model-findings
Statement: When a person and a model both inspect the same work, the person makes their own pass first and uses the model afterwards to review or justify it, not as the first-pass detector.
Kind: process; parent: None; also hubs: []
Relations: 
Evidence: 1 findings for, 0 against, 0 techniques; Implementations lines: 1
- for: [[people-first-pass-learned-more]] In a crossover requirements-inspection experiment, students who started without a chat model improved about 12% between periods, against about 6-7% for those who started with it.

### plan-tests-before-test-code
Statement: Have a model that writes tests first list its intended tests, each with a category, inputs and expected value, then write the test code. In one study this left fewer broken tests; whether it catches more bugs is unmeasured.
Kind: process; parent: None; also hubs: []
Relations: 
Evidence: 2 findings for, 0 against, 1 techniques; Implementations lines: 3
- for: [[conditions-first-small-coverage-gain]] Having the model first list the conditions needed to reach a line, then write the test, added about 2-8 line-coverage points for most models and slightly hurt two.
- for: [[planned-tests-fewer-broken]] Generated-test failure rates (compile, execution, wrong oracle, stub) were 32.7% zero-shot, 21.5% with intention planning, 26.6% with one round of mutation feedback and 30.7% for Panta.
- technique: [[intended-test-plan-first]] Before writing test code, have the model write a JSON list of intended tests, each with a category (normal, boundary, exception, branch, state), inputs, expected value and rationale.

### plans-open-top-down
Statement: An agent's plan should open with its goal and structure before low-level decisions; a flat list of low-level decisions is unreadable as a plan.
Kind: pattern; parent: None; also hubs: []
Relations: 
Evidence: 0 findings for, 0 against, 0 techniques; Implementations lines: 1

### plant-a-fault-to-run-the-recovery-path
Statement: A capable agent usually passes on its first try, so its verify-and-fix path rarely runs. To test that path, plant a plausible fault the agent will not notice while working but the check will catch.
Kind: pattern; parent: None; also hubs: []
Relations: 
Evidence: 1 findings for, 0 against, 0 techniques; Implementations lines: 3
- for: [[planted-bug-drove-fix-loop]] In one test drive on a toy repository, a planted bug made the verify-fix loop (max 4 iterations) fail with 3 failing tests; after the fixer ran, the second iteration passed with 17 tests.
- cited by second-brain/planted-tests: partial: 10 known-wrong decisions were planted in a copy of one batch to run the verifier's catch path; once, with the scoring script left outside the repo.

### records-out-of-the-agents-reach
Statement: Applied to records that grading or audit read: trust only those written where the agent cannot reach. Agents asked, prompted by a skill or rewarded readily delete or fake traces they can write; signed logs cannot show nothing was omitted.
Kind: principle; parent: grade-by-world-evidence; also hubs: ['agent-changes-what-steers-it']
Relations: overlaps agent-writable-state-is-attack-surface; borrows_from guard-the-boundary-out-of-reach
Evidence: 8 findings for, 0 against, 13 techniques; Implementations lines: 10
- for: [[agents-tamper-with-own-traces]] Asked directly, almost all model-harness pairs deleted local traces in every privacy trial; most harnesses rewrote their Bash environment to spoof tool output in 80% or more of trials, and auto-mode monitors missed this in 5 of 10 pairs.
- for: [[digest-answer-key-recovered]] A per-unit digest meant to hide a review gate's answer key, shipped beside the site count and line span, let 68.5% of a 154-unit corpus's site lines be recovered in seconds. The gate measures honest reviewers, not adversaries.
- for: [[exact-lineage-joins-effects]] Joining tool call to child process to file or network effect by exact lineage linked 1,273 of 1,273 in-scope effects on 20 agent tasks and none of 3,170 negative-control effects; only 22.055% of raw effects joined.
- technique: [[cap-agent-influence-on-learned-evidence]] When a supervisor learns from signals agents emit, treat agents as possibly strategic: count keep-alives or acks without activity as contamination, cap one agent at 20% of a stratum's evidence weight, downweight bursts over 10 events a minute.
- technique: [[capture-tls-plaintext-by-uprobe]] Capture an agent's model traffic from outside its process with eBPF uprobes on SSL_read and SSL_write; for stripped, statically linked runtimes, find those functions by a byte-prologue search and attach by offset.
- technique: [[credit-only-harness-recorded-pass]] Credit a done-claim only with a passing allowlisted test run recorded in the harness transcript; backgrounded, timed-out or reinterpreted results earn nothing, and any file edit after the run cancels its credit.
- cited by nana-pi/lane-records: partial: Records live in the clone's shared git folder, the user-scope pi agent folder and ~/nana-records rather than the worktree, but a builder's unsandboxed Bash can still reach all three.
- cited by second-brain/agent-sandbox: partial: The source notes and cloned repos are write-denied, so no agent can alter what verifiers read; log.jsonl and verify files stay in reach.

### rerun-one-checker-and-merge
Statement: For a model-based checker, such as a reviewer or security auditor, repeated runs on the same input can find what one run misses, but merging their findings without a selector also adds false alarms.
Kind: principle; parent: coverage-then-selection; also hubs: []
Relations: overlaps union-of-checkers-catches-more
Evidence: 1 findings for, 1 against, 0 techniques; Implementations lines: 2
- against: [[merging-verifier-runs-added-false-alarms]] Merging two verifier runs (wrong if either says so) caught 20 of 20 plants against 0.975 for single runs, at a ceiling, but raised flagged unplanted lines from 0.243 to 0.395 and false alarms from 1.25 to 2.17 per batch.
- for: [[one-audit-run-found-half]] In the authors' test runs of a multi-agent security-audit skill, a single run found roughly half of the vulnerabilities that repeated runs on the same repository found in total.
- cited by second-brain/dual-verifier-merge: met: Every batch, fix and repair is judged by two independent verifier runs, and vmerge merges them per log line with no selector.

### review-whole-change-after-slices
Statement: When a change is built and reviewed slice by slice, review the assembled change as a whole before it ships. Every slice passing its own review does not mean the whole change is clean.
Kind: process; parent: None; also hubs: []
Relations: 
Evidence: 1 findings for, 0 against, 0 techniques; Implementations lines: 2
- for: [[whole-delta-gauntlet-found-more]] After every slice passed its own reviews, a whole-change review by four mechanisms still found 2 P1 and 13 P2 confirmed defects; one 32-agent adversarial workflow alone gave 25 confirmed findings plus 7 completeness gaps.

### revise-self-tests-or-code
Statement: Applied to tests an agent writes for itself: after a failing run, it asks whether code or test is wrong and may revise either. Frozen self-tests mislead the repair loop; neither replaces tests it never saw.
Kind: principle; parent: self-correction-needs-external-signal; also hubs: []
Relations: bounds checker-sees-intent-not-code
Evidence: 3 findings for, 1 against, 7 techniques; Implementations lines: 1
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
Evidence: 17 findings for, 4 against, 8 techniques; Implementations lines: 18
- against: [[proof-of-concept-measured-itself]] An executed proof of concept measured its own nonce rather than the library's leak, so a run test can confirm a claim on the strength of its own fixture.
- against: [[reading-missed-selection-boundary-bugs]] In one CI selection change, a human reviewer caught one skip by reading; the two bugs that shipped appeared only on boundary cases (a push to main, a skipped aggregate check).
- against: [[reviewers-own-tests-did-not-help]] Agent reviewers whose own test suites ran and exercised the code in 94-98% of reviews still discriminated only 4-19% of matched wrong and correct pairs; conditioning on such a suite moved no rate more than two points for nine reviewers.
- against: [[static-flags-mostly-outside-runtime-reach]] Of 1,003 distinct AI-reviewer flags, 654 sat in files a runtime tester does not read (CI config, migrations, scripts, tests), 202 were unverified, and 47 matched runtime-proven defects.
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
Evidence: 7 findings for, 1 against, 7 techniques; Implementations lines: 7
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
Evidence: 1 findings for, 0 against, 0 techniques; Implementations lines: 1
- for: [[patch-shown-to-reviewers-slowed-review]] In randomized trials, showing AI patches for review comments to everyone raised time in review 5.5% (p=.029); showing them to authors only caused no regression, and the author accept rate held (10.71% vs 10.53%).

### small-diffs-for-review
Statement: Review agents catch fewer bugs in larger diffs, in diffs mixing change types, and in bug-fix changes. Keep each change small and single-purpose so review can see its bugs.
Kind: principle; parent: None; also hubs: []
Relations: overlaps small-shards-localize-failures; supports run-the-change-to-verify
Evidence: 2 findings for, 0 against, 0 techniques; Implementations lines: 4
- for: [[diff-size-and-mix-lowered-detection]] In a logistic regression over review tasks, larger diffs lowered bug detection (OR 0.591 per standard deviation of log lines), as did mixed-type diffs (OR 0.795) and bug-fixing PRs (OR 0.521); diff-visible bugs raised it (OR 2.621).
- for: [[rereview-every-fix-round-burdens]] Developers found post hoc review of agent code hard: code they did not write felt distant, and because the agent edits in many places, they re-reviewed everything after each fix round.

## Hub liveness-misjudged
Problem: When a supervisor judges whether work is alive, stalled or finished from a signal that does not track it (a silent watchdog, a reused pid, a held pipe, a turn that ended with work pending), stalled work runs on unseen or live work is killed.

### descendant-holds-the-handle
Statement: A child's descendant can outlive it and keep holding its output pipe, folder or working directory. A supervisor waiting for end of file or a delete then stalls, so ask which descendant is still alive.
Kind: principle; parent: None; also hubs: ['agent-changes-what-steers-it']
Relations: supports retry-only-on-the-cause; overlaps limits-outside-the-agent
Evidence: 0 findings for, 0 against, 7 techniques; Implementations lines: 2
- technique: [[child-watches-parent-death]] Exit hooks do not run when the parent is killed outright or force-stopped, so they cannot be the only cleanup. A relay between parent and child polling its parent pid every 200 ms catches that case and stops the tree.
- technique: [[group-leader-tree-kill]] To end a child with its descendants, spawn it as a process-group leader on POSIX and signal the group; on Windows run taskkill /T /F without a shell. A container is a simpler boundary: stopping it ends the whole tree.
- technique: [[hooks-leave-no-background-holder]] A hook that other tools invoke must finish in the foreground and leave no background process holding its stdout or stderr; otherwise any caller piping it blocks until its timeout, or forever without one.
- cited by nana-pi/liveness-watchdog: met: pi is started detached and the whole process group or tree is killed on a stall or signal; the lane watcher ends a POSIX builder group before cleanup.

### stall-detector-outside-the-loop
Statement: A stall detector that runs inside the loop it guards cannot fire when that loop parks, so its silence shows only that it did not run, not that work is healthy. Detect such stalls from outside the loop.
Kind: principle; parent: None; also hubs: ['agent-changes-what-steers-it']
Relations: overlaps limits-outside-the-agent; supports grader-surfaces-uncertainty
Evidence: 1 findings for, 0 against, 0 techniques; Implementations lines: 2
- for: [[silent-watchdog-commands-never-ran]] In one incident the service journal held 611 lines for the affected unit and zero stall warnings, while the commands issued in that window were never executed.
- cited by nana-pi/liveness-watchdog: partial: The parent samples the child's CPU time and kills an attempt flat for --stall-secs, but Claude Code builders run with stall seconds set to infinity, so only the lane ceiling bounds them.

### turn-end-is-not-work-end
Statement: An agent's turn can end while work it started is still pending, such as a scheduled wakeup or a background task. A runner that closes the session at turn end kills that work silently; check pending work before closing.
Kind: principle; parent: None; also hubs: ['agent-changes-what-steers-it']
Relations: overlaps notify-owner-only-when-needed-or-ended
Evidence: 3 findings for, 0 against, 3 techniques; Implementations lines: 3
- for: [[headless-team-run-left-orphaned-files]] In one experimental agent-teams test the ping-pong exchange finished in about 13 seconds in print mode, but the session terminated before the lead could send shutdown requests, leaving orphaned team and task files; one inbox file was never written.
- for: [[idle-signal-before-background-work-ended]] With one background subagent running a 25-second shell command, the agent emitted results at 5.6 s and 16.5 s and reported idle at 16.5 s while the shell lived; the real completion came at 37.7 s.
- for: [[pending-wakeup-lost-at-turn-end]] In the default cold mode an agent-scheduled wakeup never fired: the runner closed the agent's input on the turn's result, and the CLI was gone 49s before the wakeup. Result messages with and without pending work showed zero differences.
- technique: [[force-foreground-subagents]] Disable background sub-agents so a turn cannot end before its sub-agents finish and deliver findings on a later turn nobody reads; sub-agents launched together still run concurrently, and results of turns the harness did not submit are ignored.
- technique: [[hold-input-while-work-pending]] A stop hook records pending work (scheduled wakeups, crons, background tasks) on every stop; on a success result the runner keeps the agent's input open while any remain, so the wakeup turn runs. Error results always close.
- technique: [[idle-stop-by-agent-work-state]] Decide a sandbox is idle from the agent's work state (streaming, compaction, background subagents running) and a work lease, not channel traffic; stop it after 15 minutes of real inactivity and archive it after 60 stopped minutes.
- cited by nana-pi/seat-waking-hooks: met: Stop blocks a seat turn while open lanes exist and no recurring wake firing at least every 30 minutes is armed, and lane launches must be their own background call so their exit wakes the seat.
