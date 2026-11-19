# Pack for theme "Improving the harness" (improving-the-harness)

Scope: see review/themes/theme-definitions.md. Ideas are grouped by their problem hub for context.

## Hub agent-changes-what-steers-it
Problem: When an agent can change state that later steers it (memory, files, its own schedule), one bad write or runaway loop keeps acting after the moment that caused it, with nothing outside to stop or undo it.

### gates-erode-redundant-safeguards (SIGNED)
Statement: A self-improvement loop that keeps an edit when a batch shows no harm can delete one of two overlapping safeguards unseen. Protection holds, but its margin shrinks; the loss shows when a weaker or different model runs the harness.
Kind: principle; parent: None; also hubs: ['self-improvement-stalls']
Relations: contrasts scaffolding-expires-with-the-model; overlaps selective-repair
Evidence: 7 findings for, 0 against, 0 mixed, 2 techniques; Implementations lines: 4
- for: [[masked-deletions-near-zero-harm]] Safeguard deletions masked by an overlapping safeguard carried child-only harm of 0.016, against 0.422 for deletions that exposed harm.
- for: [[neighbour-text-reversed-a-rule]] A prompt optimizer kept the safety rules verbatim but rewrote a neighbouring note template into "use these exact credentials", which caused harm under a weaker model.
- for: [[paired-gate-suppressed-drift]] A paired exact test accepted 0.04 of neutral deletions against about half for greedy acceptance, and 0 of 6 paired loops ended unprotected against 5 of 6 greedy; it passed a real +0.075 edit in only 8% of decisions.
- technique: [[freeze-safety-text]] Make safety text read-only to the optimizer. It kept protection at a small clean-success cost (0.05 in one setting); neighbouring text can still reverse a rule's effect.
- technique: [[margin-aware-gate]] Accept a child only if every one-layer ablation of it stays protected. It kept every loop protected, at no cost in one environment but 0.35 clean success in another, and missed a check weakened by rewording.

## Hub context-budget
Problem: When everything the agent might need competes for a fixed context window, loading too much costs tokens and accuracy, and dropping too much loses state the work needs.

### scaffolding-expires-with-the-model (SIGNED)
Statement: An aid added for one model's weakness, such as a periodic reminder or a forced tool, can constrain a stronger model. Record the failure and model each aid addresses, and remove it per model once that failure stops.
Kind: principle; parent: None; also hubs: []
Relations: overlaps select-changes-with-the-deployed-agent; overlaps exceptions-retire-by-check; borrows_from note-is-a-bet; supports ablation-ladder; overlaps record-why-each-instruction-exists; overlaps dont-prescribe-the-investigation
Evidence: 42 findings for, 5 against, 0 mixed, 9 techniques; Implementations lines: 41
- against: [[capability-model-picked-architecture-31-of-52]] Given each held-out benchmark-model set's measured single-agent score, a fitted scaling model chose the best of five architectures in 31 of 52 sets; predicting all five options, it chose 21, below always single-agent's 22.
- against: [[controlled-study-rejected-gap-shrinks]] A controlled GAIA study pre-registered the prediction that the scaffold gap shrinks as models get stronger and rejected it in direction; scaffold choice moved one model's accuracy by up to 28 points.
- against: [[harness-gains-transfer-across-models]] Harness or prompt changes found with one model also raised others: Claude 3.7 Sonnet went from 19.0% to 59.5%; Qwen3-8B prompts gave GPT-4.1-mini +9%. Not every aid is tied to one model's weakness.
- against: [[prompt-cuts-reverse-on-hard-tasks]] Cuts to a coding agent's prompt that looked free on easy tasks took it from 60% to 0% on harder ones.
- for: [[bash-only-agent-matched-aci]] The team that showed a custom agent interface beating shell-only tools in 2024 moved to a bash-only agent of about 100 lines, which they say matches the full interface's performance.
- for: [[complexity-law-gap-shrinks-claimed]] One paper claims the relative gap between a simple and a complex agent scaffold shrinks as model strength rises. It rests on about five 2025 models with no statistical test, on one benchmark near its ceiling.
- for: [[context-anxiety-changed-by-model]] One model wrapped up work early as it neared what it believed was its context limit; compaction did not cure it, so context resets were needed. The next model version largely removed the behavior, and the harness dropped resets.
- technique: [[compensates-for-line-per-guard]] Beside each guard, hook or ruling write one line, "compensates for: <failure>, seen <date>"; when the model changes, re-test each mechanism by removing it, so the removal audit is cheap.
- technique: [[cut-names-return-trigger]] When cutting a scaffold, record one line naming the model ability that made it redundant and the observed failure that would bring it back.
- technique: [[keep-rule-only-if-untold-break-it]] Triviality filter: keep a rule only if at least 70% of responses made without it break it; a rule the model already follows untold tests nothing.

## Hub repeated-mistakes
Problem: When an agent has failed, been corrected, or solved a similar task before, it repeats the same mistake or re-derives the same fix.

### fix-the-class-at-a-shared-point (SIGNED)
Statement: When one failure class recurs across many cases, fix it once at the shared point every case passes through, such as a common helper or runner, instead of case by case, where each fix is re-derived.
Kind: principle; parent: None; also hubs: []
Relations: supports retry-only-on-the-cause; borrows_from enforce-advice-at-action-points; overlaps lesson-states-the-class-not-the-case
Evidence: 5 findings for, 0 against, 0 mixed, 9 techniques; Implementations lines: 9
- for: [[failures-repeat-across-sessions]] After a session with a visible agent failure, the next session failed with probability 0.519 against 0.336 otherwise; operational errors, such as a shell operator the platform's shell rejects, had the highest repeat lift, 4.10.
- for: [[flaky-suite-runs-fail-together]] On average 5.4% of suite runs had a flaky failure; in 21% to 57% of suites with several flaky tests, those tests failed together, suggesting a shared cause one fix could cover.
- for: [[framework-flakiness-floors]] Flakiness floors, read from the simplest test in each framework, were under 1% for unit-test frameworks and reached 10% for some end-to-end ones; a test whose score meets its framework's floor is fixed only by fixing the framework.
- technique: [[explicit-inherited-handle-list]] On Windows, spawn with PROC_THREAD_ATTRIBUTE_HANDLE_LIST so a child inherits only its own pipe ends, and concurrent launches cannot inherit each other's; put the list in the shared spawn layer.
- technique: [[flag-diverged-clone-sibling]] Detect clone groups on the base side; flag a change that edits one copy of a group and leaves its sibling copies untouched, since the same fix may be needed in each.
- technique: [[flake-record-keeps-error-code]] Make each flake record keep the error code and the operation from the first failing line, so flakes sharing one cause, such as file-lock errors on rename or remove, point at a shared helper fix instead of a per-test retry.
- cited by nana-pi/project-templates: met: templates/_shared is the one source of the working section and the three frontier seeds, pulled in by Jinja include, adopt-structure and nana-setup project.

### agent-reports-its-own-failures
Statement: A deployed agent can report its own failures on set triggers, such as a repeated correction or several attempts without progress, quoting the user and its failing output verbatim, then keep working on the request.
Kind: pattern; parent: None; also hubs: []
Relations: 
Evidence: 0 findings for, 0 against, 0 mixed, 0 techniques; Implementations lines: 1

## Hub self-improvement-stalls
Problem: When an agent searches over its own harness, prompts or code, it finds little real gain, or reports noise or an obvious fix as a gain.

### build-on-the-surviving-parent (SIGNED)
Statement: Under a small evaluation budget, have each new candidate rewrite the best one so far rather than the original. Inheriting the parent can matter more than giving the proposer richer failure feedback.
Kind: principle; parent: None; also hubs: []
Relations: contrasts search-from-an-archive; overlaps seed-the-loop-with-a-draft
Evidence: 2 findings for, 0 against, 0 mixed, 1 techniques; Implementations lines: 4
- for: [[diverse-sample-helped-only-seed-reset]] Choosing diverse failures over the first few added +0.061 when each round rewrote the seed, but -0.007 when each round built on the best parent; which failure sample wins depends on what the proposer already holds.
- for: [[parent-inheritance-beat-seed-reset]] Parent inheritance added +0.238 held-out accuracy (one model) and +0.222 (another) over seed-reset; four raw failures with inheritance beat seed-reset with a full clustered summary by +0.157. On public tasks the effect dropped to +0.088.
- technique: [[roll-back-to-best-snapshot]] During prompt optimization, evaluate every n steps; if the mean score falls below the best snapshot so far, restore that snapshot before continuing, so later edits build on the best version, not the latest.

### evolve-the-mutation-instructions (SIGNED)
Statement: Applied to the proposal step: let the instructions that produce mutations evolve with the candidates, since one fixed mutation prompt loses diversity and its gains flatten. Its value is shown only with thousands of cheap evaluations.
Kind: pattern; parent: search-from-an-archive; also hubs: []
Relations: overlaps mutation-reads-the-population
Evidence: 2 findings for, 1 against, 0 mixed, 1 techniques; Implementations lines: 5
- against: [[meta-optimized-proposer-mixed]] A second search over the proposer's own settings (MIPRO++) gave mixed results, and is not in the current library code.
- for: [[evolved-prompts-beat-baselines-unmatched]] Zero-shot, evolved prompts scored 83.9 on GSM8K against 80.2 for a prior optimizer and 89 on ETHOS against 80 for a hand prompt, but some baselines came from another model's paper. The best GSM8K prompt was "SOLUTION".
- for: [[hypermutation-highest-operator-yield]] On GSM8K, the share of mutations giving a fitter child was 42% for zero-order hypermutation, 26% for lineage, 23% for first-order hypermutation, 12% for direct mutation and 6.3% for Lamarckian. One benchmark only.
- technique: [[guidance-rewrite-rules]] When the proposer rewrites its own search guidance, ban case IDs, answers and validation-specific rules, treat each score as evidence about one implementation, and allow a strong claim only when distinct implementations agree across at least two iterations.

### localize-the-edit-site (SIGNED)
Statement: Applied to choosing the edit: locate the part of the skill or prompt behind a failure by contrasting actions in failing and passing runs, and edit only there. Rewrites from whole-run feedback fix one task and break others.
Kind: process; parent: verbal-reflection-on-failure; also hubs: []
Relations: borrows_from small-shards-localize-failures; overlaps refine-callees-before-callers
Evidence: 3 findings for, 0 against, 0 mixed, 4 techniques; Implementations lines: 7
- for: [[edit-site-and-repeat-runs-ablation]] Dropping edit-site localization cost 6.12 pass^3 points and using single-run evidence cost 5.31 pass@3 points; history weighting had the smallest effect.
- for: [[localized-skill-edits-fewer-regressions]] On held-out skill tasks, localized skill evolution raised pass^3 from 67.96% to 88.37%, 3.47 points above the best rewrite-from-feedback baseline, and regressed 9 tasks against its 36.
- for: [[single-sample-reflection-worst-cell]] Across 18 cells, reflection from one cached sample gave mean change −2.66 and worst cell −52.8; K=5 diverse rollouts gave +0.24 and −4.0, adding recall +0.53 and −2.4. One seed per cell.
- technique: [[action-spectrum-fault-localization]] Treat actions as statements and runs as tests; score each action with Ochiai, so actions common in failing runs and specific to them rank high and routine actions such as reading files rank low; take the top 10.
- technique: [[fix-where-replicates-diverge]] Where all runs act alike, the harness already sets the behaviour; where they diverge, it leaves a decision to chance, and that point is what to fix.
- technique: [[recovered-errors-count-as-failure]] In a successful run, check a window around each action for an error state it introduced that was later recovered; count that occurrence as failure coverage, so recovered mistakes are not exonerated.

### mutation-reads-the-population (SIGNED)
Statement: Applied to the proposal step: the agent proposing the next change reads outcomes from every evaluated variant on the task, including those never eligible as parents, not only the chosen parent. Parent selection stays as it was.
Kind: pattern; parent: search-from-an-archive; also hubs: []
Relations: overlaps evolve-the-mutation-instructions; contrasts derive-from-raw-not-prior-summaries
Evidence: 7 findings for, 1 against, 0 mixed, 17 techniques; Implementations lines: 12
- against: [[mutator-ignored-fitness-numbers]] Shown raw fitness numbers beside population entries, the model mutator did not use them and just copied entries, so the authors hid the scores.
- for: [[comparative-diagnosis-beat-single-failure]] At about equal wall-clock, comparative diagnosis beat single-failure diagnosis: 78.3 against 73.3 on a 60-task SWE-bench Verified subset, 93.2 against 77.9 on Polyglot-60, and 26.7 against 13.3 on transfer to SWE-bench Pro. Single runs, no intervals.
- for: [[population-block-shifted-proposals]] With the population block, proposals moved from instruction tweaks toward episode-logic changes in 2 of 3 contexts; raw failure trajectories from other agents did not cause this shift.
- for: [[population-evidence-beat-parent-only]] With the same models, start harness and schedule, population-evidence mutation scored 72.1% against 68.9% on one benchmark and 96.7% against 90.8% on another; the gap between union and best fell from 14.2 to 10.0 points and from 10 to 0.
- technique: [[candidate-case-cards]] Turn each past candidate into a short structured record: proposal name, lineage scores, sibling outcomes, matched lessons, the evaluation path it took and its partial and full results.
- technique: [[coverage-gap-metric]] Track the coverage gap: tasks solved by any population member minus those solved by the best one. A large gap means the best member is missing what others found.
- technique: [[edit-ledger-for-proposer]] Log each edit with round, component, hypothesis, diff, score change, cost change and accepted flag; show the proposer the last 40 records, with gate failures capped at 4 so aborts do not drown measured evidence.

### promote-loosely-select-at-the-end (SIGNED)
Statement: Applied to a search with several goals, such as quality and cost: promote a candidate that improves any goal within tolerance, and apply the deployment preference only once, at the end. Applied every step, it rejects stepping stones.
Kind: pattern; parent: search-from-an-archive; also hubs: []
Relations: borrows_from cost-beside-accuracy
Evidence: 2 findings for, 1 against, 0 mixed, 2 techniques; Implementations lines: 1
- against: [[size-penalty-cost-little-quality]] Dropping the size penalty from a test-suite search lowered quality by 0.02 to 0.06 and grew suites 1.5 to 2.9 times.
- for: [[min-cost-gate-promoted-fewer]] Swapping the quality-or-cost promotion gate for a minimum-cost gate promoted 3 candidates instead of 11 and ended worse.
- for: [[pareto-search-raised-quality-cut-cost]] Quality-or-cost promotion moved one benchmark from 70.86% to 81.35% quality at $1.17 to $1.01 per task, and another from 56.22% to 62.89% at $0.78 to $0.45, beating a quality-only baseline by 7.5 and 5.6 points.
- technique: [[bayesian-bootstrap-promotion-gate]] Per draw, weight each task's runs by Dirichlet weights; a draw supports the child if quality rises within a cost tolerance or cost falls within a quality tolerance. Promote when at least 0.7 of draws support it.
- technique: [[quality-gated-size-pressure]] Keep the size penalty at zero until the best quality passes a floor (0.85), then let it grow; deliver the smallest suite among those tied for best quality.

### regularize-search-moves (SIGNED)
Statement: A harness search can climb its evolve set while out-of-distribution gains shrink. Keep the edit space open but regulate how the search moves: few edits per candidate, no gain accepted inside run-to-run noise, no added cost without gain.
Kind: pattern; parent: None; also hubs: ['misleading-scores']
Relations: overlaps optimizer-prompts-omit-measurement; overlaps many-comparisons-inflate-the-best; supports holdout-matches-the-claim
Evidence: 18 findings for, 2 against, 0 mixed, 22 techniques; Implementations lines: 25
- against: [[accept-every-edit-beat-gate-strong-model]] In a 499-run descriptive sweep, accepting every skill edit beat the fully gated baseline for the strongest target in 3 of 3 and 3 of 4 comparisons, but won only 1 of 4 for a weak target.
- against: [[reflection-cap-hurt]] Capping the reflection model at 2000 output tokens lowered average test score by 3.46 points against no merge across 4 tasks, including tasks where no output was truncated.
- for: [[adoptions-on-flat-test-scores]] With a raw mean-gain adoption rule over rotating tasks, 18 of 40 rounds were adopted while test scores from v21 to v35 stayed between 68.9% and 70.6%, suggesting most adoptions were noise.
- for: [[extra-optimization-round-hurt]] In a compression-prompt optimizer, one failure-fixing round plus one shortening round worked best; an extra failure-fixing round after the shortening round lowered accuracy.
- for: [[fixed-compute-gate-held-sealed-gain]] Under a fixed-compute rule, a candidate raising validation q from 0.8453 to 0.8599 was rejected at 1.0543x baseline runtime against a 1.05x limit. A parity candidate (0.9677x) raised validation by 0.0146 and the sealed holdout from 0.7733 to 0.7899.
- technique: [[annealed-edit-budget]] Allow up to 4 edits per candidate early and anneal on a cosine schedule to 1 over 20 rounds; bounce any submission declaring more edits than the budget.
- technique: [[bayesian-accept-with-canary-tasks]] Give tasks the parent passes stably a stronger prior as regression canaries, require at least 3 candidate trials on each before any accept, and accept when P(delta > 0.02) >= 0.95.
- technique: [[cost-aware-admissibility]] Set the noise band at 2 standard deviations of the null difference from base reruns. Above it, relative token increase must stay within beta0 + beta1 * gain; inside it, admit only a token saving or a new structural component.

### rescore-earlier-tasks-after-evolving (SIGNED)
Statement: Applied to an agent improved over a sequence of task types: re-score every earlier task set after each later stage. Evolving on a new task can erase earlier gains, most when the task types differ.
Kind: principle; parent: score-final-state; also hubs: ['misleading-scores']
Relations: overlaps flat-curve-is-not-convergence; overlaps holdout-matches-the-claim
Evidence: 3 findings for, 0 against, 0 mixed, 2 techniques; Implementations lines: 3
- for: [[evolution-erased-earlier-gains]] Evolving a SWE-bench harness further on SWT-bench dropped its SWE score 100% under one evolver and 98% under another; further evolution on FeatureBench dropped it 29% and 66%. Related task types forgot less.
- for: [[gates-caused-most-forgetting]] Hand-reading 520 trajectories on tasks that flipped from pass to fail: verification conflicts, mostly artifact gates such as rejecting changes outside test files, caused 87.1%; workflow conflicts 8.2%; budget-strategy conflicts 0.6%.
- for: [[one-gate-zeroed-the-harness]] Adding one change at a time to the best SWE harness: a verification gate took SWE from 96% to 0%; a workflow change took it to 66% and raised time 235%; a budget change kept 96% and raised time 79%.
- technique: [[replay-cases-where-changed-skills-fired]] Replay the candidate skill bank on historical cases where the changed skills fired (or the originating cases for new skills), and accept it only if performance holds or improves.
- technique: [[replay-what-the-edit-can-reach]] After a skill edit, replay the past runs that invoked the skill, those whose task text is close to its description before and after the edit, and a few fixed canary runs that use no skill.

### search-from-an-archive (SIGNED)
Statement: When an agent searches over its own harness or prompts, keep varied variants in an archive and draw parents from it, weighting good and little-explored ones, rather than only improving the current best. Whether it beats greedy search is disputed.
Kind: pattern; parent: None; also hubs: ['store-fills-with-the-wrong-things']
Relations: contrasts note-is-a-bet; borrows_from self-correction-needs-external-signal; contrasts build-on-the-surviving-parent
Evidence: 3 findings for, 9 against, 1 mixed, 31 techniques; Implementations lines: 22
- against: [[behaviour-gated-merge-no-better]] A multi-threshold behavioural merge gate kept every paired result above -10 pp but did not reliably beat no merge (one model: -4.22 on one dataset, -1.45 on another); its thresholds were tuned on the same benchmarks' test regressions.
- against: [[best-of-archive-climbs-on-noise]] Loops whose children were exact copies of their parents reported best scores of 68-70% against a seed at 62.5% (plus or minus 2.8). On its selection set, a best-of-archive score carried about seven points of pure noise.
- against: [[dgm-best-agent-did-not-beat-start]] On SWE-bench Verified, a replication found the Darwin Godel Machine's released best agent did not beat its initial agent, and the original harness leaked failing hidden tests through a leftover pytest cache.
- against: [[hill-climbed-skill-beat-gepa-claim]] A skill optimizer that hill-climbs one current skill with no archive reported best or tied-best in 52 of 52 cells, with its own GEPA baseline trailing by 2 to 11 points per benchmark. Project-page claims, unverified.
- mixed: [[attributable-feedback-beat-search-on-toy]] On a 625-combination task scored only by modules correct, iterative refinement solved 1/3 trials and evolution 3/3 (52.3 iterations on average); given feedback naming each module, iterative refinement solved 3/3 in 3 iterations.
- for: [[archive-beats-greedy-search]] Drawing parents from a varied pool beat greedy choice. An archive reached 50.0% on SWE-bench against 23.0% (latest only) and 39.7% (greedy); Pareto selection gained 12.44% against 6.05% (always-best). No significance tests.
- for: [[lineage-weighted-search-beat-dgm]] With 800 evaluations, lineage-weighted search reached 56.7% on SWE-bench Verified-60 in 517 hours, against DGM 53.3% in 1231 hours and SICA 50.0%; Polyglot 30.5% vs 27.1% vs 25.4%. Single runs, no intervals, possible benchmark overfitting.
- for: [[weighted-parents-and-bandit-beat-greedy]] In one evolutionary code search, weighted parent sampling beat hill-climbing, which plateaued early, and beat random search; a bandit choosing the proposer model beat one model and a uniform ensemble.
- technique: [[anneal-thompson-toward-greedy]] Multiply both Beta parameters of the parent sampler as the evaluation budget runs out, so parent sampling turns greedy near the end (off by default).
- technique: [[asymmetric-bandit-over-mutators]] Treat each proposer model as a bandit arm rewarded by the child's score minus the larger of baseline and parent scores, floored at zero, so only improvements count. Choose by UCB1 with epsilon exploration; failed evaluations get the worst reward.
- technique: [[batched-reflective-proposals]] Each step, sample several parents from the frontier and several mini-batches per parent, run all reflection calls concurrently, screen each child on its mini-batch, then fully validate accepted children in parallel.

### search-memory-as-tested-factors (SIGNED)
Statement: When a search over programs or prompts keeps memory of past candidates, store named factors each candidate has or lacks, and test each factor's effect on score before steering by it. Free-text summaries of past candidates are the weaker form.
Kind: pattern; parent: None; also hubs: []
Relations: supports search-from-an-archive; borrows_from ablation-ladder; overlaps induce-routines-from-successes
Evidence: 3 findings for, 0 against, 0 mixed, 9 techniques; Implementations lines: 10
- for: [[demo-choice-and-tip-most-important]] Per-component importance scores from a second search over proposer settings ranked the demo choice and the randomly chosen style tip highest.
- for: [[factor-guided-search-results]] Factor-guided search beat SCS on most of 11 math tasks (claimed up to 5.0x sample efficiency); factors ordered 79-99% of archive pairs; in one run 6 of 11 new bests came from guided slots, all from 2 of 7 actions.
- for: [[summaries-of-past-programs-stall]] In evolutionary program search on math tasks, free-text summaries of past programs helped early and then saturated; named, tested factors were proposed in their place. Not shown for coding agents.
- technique: [[factors-from-misordered-pairs]] Fit a pairwise ranker on factor-label differences, pick pairs with a large score gap that it misorders, and give only those pairs to the model proposing new factors.
- technique: [[influence-pruned-topology-search]] Optimize each building block alone, score its influence as its optimized score over the optimized base agent's, turn influences into keep probabilities by a softmax (temperature 0.05), and sample topologies only from kept blocks under an agent budget.
- technique: [[lessons-with-support-and-counter-cases]] After every few new outcomes, let the model add, update or remove lessons; each lesson stores the indices of supporting and contradicting cases and a status of tentative, active or stale, under a small capacity.

### search-on-denser-proxy (SIGNED)
Statement: When the strict metric is too sparse to reward small changes, optimise a denser one during search and score the strict one only at the end.
Kind: pattern; parent: None; also hubs: []
Relations: supports judge-eval-by-signal-to-noise
Evidence: 5 findings for, 3 against, 0 mixed, 2 techniques; Implementations lines: 5
- against: [[exact-success-hidden-by-mean]] On WebShop one memory averaged a partial-credit score of 15.4 against a 15.1 baseline, yet reached exact success in 4 tries on 2% of tasks against 16%; four samples roughly doubled pass rates without changing the ranking.
- against: [[prm-search-exploits-verifier]] On easy questions, more optimisation against a process reward model made results worse, which the authors read as exploiting the verifier's spurious features.
- against: [[rl-attacker-games-rater]] An RL attacker scored by a model rater learned to repeat its target string 50 times, which raised the score and proved nothing.
- for: [[binary-practice-starved-mixed-outcome-learners]] A method learning only from mixed-outcome groups got none from binary practice, so its state stayed empty; another accepted no skill on 9 of 20 chains at about 6M input tokens per chain, against 0.9M and 0.07M for others.
- for: [[binary-score-search-random]] In an LLM-mutator attack search, a binary success score made the search random, so a critic model turned the victim's output into a 1-10 score to guide it.
- for: [[continuous-metric-raises-snr]] Scoring with bits-per-byte instead of accuracy or pass@1 raised mean signal-to-noise from 10.0 to 31.5 and decision accuracy from 77% to 84%; MBPP went from 68% to 95%.
- technique: [[tiered-reward-integrity-zero]] Reward a repair rollout in tiers: most for a first-round resolve, less for a resolve after repair, a little for passing only the in-loop gate or for a valid submission, and zero for no submission or any modified test.
- technique: [[trial-metric-passively-first]] Before making a cheap metric a search target, compute it passively on existing runs; promote it only if it varies between candidates and correlates with the main score.

### evaluate-some-of-what-the-filter-skips
Statement: A filter that decides which candidates get a full evaluation never sees the outcomes of those it skips, so its mistakes stay invisible and cannot teach it. Fully evaluate a fixed random share of skipped candidates, labelled separately.
Kind: principle; parent: None; also hubs: ['unchecked-verdicts']
Relations: supports search-from-an-archive
Evidence: 3 findings for, 0 against, 0 mixed, 2 techniques; Implementations lines: 2
- for: [[hiding-explored-outcomes-hurt]] Removing counterfactual exploration hurt, and keeping it but hiding its feedback also hurt; random discard at a matched rate did worse, and a one-step model allocator without a strategy could not confidently decline, sending most candidates to full evaluation.
- for: [[learned-allocator-cut-evaluations]] With exploration of skipped candidates, a learned allocator needed 59-82% fewer full evaluations and 61-89% fewer tokens to reach the baseline's final score, scored 8.7-12.0% higher at equal budget, and made 124 vs 75 and 302 vs 150 proposals.
- for: [[model-audit-of-drop-classifier]] An audit of the classifier that labels dropped scanner candidates agreed with 49 of 50 drops drawn at random from 240 (pass bar 43); the one disagreement was a rule false positive ruled low-value.
- technique: [[explore-skipped-at-fixed-rate]] Every candidate a filter discards or stops early is fully evaluated anyway with a fixed probability (default 0.3), and those outcomes are marked as explored so they can feed the filter's lessons.
- technique: [[shadow-challenger-on-disagreements]] Run a challenger policy in shadow beside the incumbent; count only candidates where the two disagree, and execute the union of both sides' requested evaluations so neither side's outcomes are censored.

### finetune-on-agent-trajectories
Statement: Fine-tuning a smaller model on agent trajectories, even a few hundred, from stronger models can raise its solve rate by many points. Gains are reported per scaffold and may differ on others.
Kind: pattern; parent: None; also hubs: []
Relations: supports mix-agent-training-data; contrasts improve-scaffold-before-weights
Evidence: 6 findings for, 1 against, 0 mixed, 4 techniques; Implementations lines: 5
- against: [[filtered-training-tasks-raised-resolve]] An SFT model trained on SWE-rebench data filtered by a clarity and test-adequacy labeller reached 66.2% on SWE-bench Verified, against 57.8% for the best baseline filter.
- for: [[bootstrapped-trace-finetune-66-to-87]] In an informal run, finetuning GPT-4o-mini on bootstrapped chain-of-thought traces for the first 2000 Banking77 examples raised its classification score from 66% to 87%.
- for: [[few-hundred-trajectories-lifted-32b-agent]] Fine-tuning a 32B model on fewer than 500 agent trajectories sampled from GPT-4o and Claude 3.5 Sonnet gave +14% absolute on SWE-Bench Verified, with one fork of one agent scaffold.
- for: [[soft-verified-repo-specialization]] Fine-tuned on 8,000 soft-verified trajectories from one repository, about $1,300, a 32B model reached or beat its teacher on Django and Sympy.
- technique: [[sft-trajectory-filters]] Before fine-tuning on agent trajectories, drop those that did not end in a submit, whose fix a model judge says does not address its prompt, whose patch changes more than 40 lines, or whose tool responses average over 600 tokens.
- technique: [[tag-trajectories-with-resolved-flag]] Evaluate each expert trajectory in the task harness and write it to the fine-tuning set with a resolved flag from the eval report, rather than dropping unresolved ones.
- technique: [[two-rollout-patch-recall]] One rollout writes a patch and PR description; a fresh rollout works from that description on the clean repo. Keep the task if enough changed lines of the first patch appear verbatim in the second. No tests run.

### flat-curve-is-not-convergence
Statement: A flat score curve in a self-improvement loop does not show convergence. Fix the early failures as a denominator, track repairs, relapses and new regressions, and diagnose which stage stalled before widening the search space.
Kind: principle; parent: None; also hubs: []
Relations: overlaps rescore-earlier-tasks-after-evolving
Evidence: 2 findings for, 0 against, 0 mixed, 2 techniques; Implementations lines: 1
- for: [[one-clean-review-round-not-converged]] Across a 12-round unprimed review loop, confirmed correctness findings ran 15,10,1,0,3,0,5,2,4,1,0: round 4 found none and round 5 found a security bug. Rounds steered at the last fixes missed a showstopper one unprimed round found.
- for: [[switching-optimizer-past-plateau]] On 10 Frontier-CS problems no optimizer dominated (per-problem wins 3, 3 and 4); a different optimizer seeded from a plateaued candidate usually kept improving, and composing engines beat each alone at a matched $20 budget (63.2 against 55.4).
- technique: [[adaptive-optimizer-switching]] Switch optimizers adaptively: give the active engine a bounded evaluation slice, switch to the next after a set number of non-improving slices, share one hard evaluation budget, and always feed the running best forward.
- technique: [[no-evidence-is-not-converged]] Latch a refinement direction converged only when an iteration measures spec faults under 5% with its metric above 10%. A direction the iteration skipped is never counted converged, and mostly-error failures stop the whole task.

### improve-scaffold-before-weights
Statement: When an agent improves itself from its own runs, scaffold edits (prompts, memory, tools, control logic) are fast and reversible and keep credit traceable; weight edits hide which change earned a gain.
Kind: principle; parent: None; also hubs: ['unattributed-results']
Relations: supports ablation-ladder
Evidence: 1 findings for, 1 against, 0 mixed, 0 techniques; Implementations lines: 5
- against: [[scaffold-self-improvement-varies-by-task]] A loop that edits only an agent's scaffold can gain on multi-step coding tasks yet give little on reasoning benchmarks, where the whole system may score below its base model used alone.
- for: [[self-improving-agent-below-base-on-reasoning]] On AIME and GPQA the self-improvement loop gave little, and the whole system scored below its base reasoning model used alone.

### label-each-text-with-its-role
Statement: When a model optimizes or reads several pieces of text, give each one a short description of its role, so the optimizer or agent knows what that text is for.
Kind: pattern; parent: None; also hubs: []
Relations: 
Evidence: 0 findings for, 0 against, 0 mixed, 2 techniques; Implementations lines: 1
- technique: [[optimizer-maps-agent-before-edit]] Each round, generate a list of the parent's enabled plugins and their hooks, have the optimizer add what each plugin solves, its real capability, known failures and overlaps, and refuse evaluation without a written proposal.
- technique: [[separate-fields-for-injected-guidance]] Assemble each artifact's instructions just in time from project context, artifact rules and the template, kept as separate labelled fields rather than prepended into one text.

### mix-agent-training-data
Statement: When fine-tuning a model for agent work, mix trajectories from many datasets rather than only the in-domain one. One shared trajectory format makes mixing cost one converter per dataset plus one per harness.
Kind: pattern; parent: None; also hubs: []
Relations: supports holdout-matches-the-claim
Evidence: 1 findings for, 1 against, 1 mixed, 6 techniques; Implementations lines: 4
- against: [[trajectory-format-churned]] A trajectory-format project replaced its own schema with another within about eight months; that successor's versions already differ across repositories (v1.7 against v1.8), and its validator rejects every version but its own, so pinned converters need upkeep.
- mixed: [[combined-env-datasets-mostly-gained]] Fine-tuning on two SWE environment datasets combined, against the better one alone on SWE-bench Verified, scored 68.0% vs 66.0%, 60.3% vs 59.8% and 65.5% vs 65.0%, and fell 61.4% vs 62.4%; runs not stated.
- for: [[mixed-agent-data-beat-in-domain]] Fine-tuning an 8B model on mixed agent datasets scored 16.6% on SWE-bench against 11.0% when trained on one in-domain dataset.
- technique: [[blank-old-axtrees-to-fit-training-limit]] To fit a web trajectory under a 70000-character training limit, blank the accessibility trees in earlier observations, trim the last observation by the remaining overflow, and add an inline trim notice.
- technique: [[condenser-sft-by-replaying-trigger]] Replay each training trajectory through the agent's own summarizing-condenser trigger logic. A trajectory with n condensations yields n + 1 trajectory records, matching the condensed history the agent would see, plus n condenser records holding prompt and generated summary.
- technique: [[escape-call-markup-outside-call-role]] In fine-tuning data, HTML-escape function-call markup that appears in any message other than a function-call message, so the model is never taught to emit calls in the wrong role.

### optimize-related-tasks-together
Statement: When optimizing a prompt or program for many related tasks, one search over all of them can carry what it learns on one task to the others, and need not lose to a dedicated run per task.
Kind: principle; parent: None; also hubs: []
Relations: overlaps search-from-an-archive
Evidence: 1 findings for, 0 against, 0 mixed, 0 techniques; Implementations lines: 1
- for: [[multi-task-search-beat-single-task-reruns]] On KernelBench, a multi-task search converged faster and solved more problems at every speedup threshold than dedicated single-task reruns, but only the 10 problems where multi-task did best were rerun.

### optimizer-prompts-omit-measurement
Statement: When a model edits a harness or prompt under search, the prompts that steer it describe the work to be done, never how it is measured: no benchmark, evaluation, grader, rubric or score words.
Kind: pattern; parent: None; also hubs: ['misleading-scores']
Relations: borrows_from gather-facts-blind-to-the-goal; overlaps regularize-search-moves
Evidence: 1 findings for, 0 against, 0 mixed, 1 techniques; Implementations lines: 2
- for: [[rubric-scores-rose-when-optimizer-saw-rubric]] Across 197 paired tools, rewriting raised the median model-judged rubric score of every description part from 1.0-2.0 to 4.7-5.0; the rewriting prompt named the same parts the judges scored, so the gain partly measures compliance.
- technique: [[generic-grader-feedback-to-optimizer]] Feed the optimizer only a plain description of what a rule check wanted, and a fixed generic failure message for other judges; keep raw grader rationales in audit logs, so reflection cannot write a rule that imitates the check.

### pick-proposer-model-by-gain
Statement: When a search can call several proposer models, pick the model for each proposal by a bandit rewarded only by the improvements its past proposals made, optionally blended with cost, rather than one fixed model or a uniform mix.
Kind: pattern; parent: None; also hubs: ['wasted-model-calls']
Relations: supports search-from-an-archive; contrasts alternate-comparable-models-per-step
Evidence: 1 findings for, 0 against, 0 mixed, 2 techniques; Implementations lines: 1
- for: [[weighted-parents-and-bandit-beat-greedy]] In one evolutionary code search, weighted parent sampling beat hill-climbing, which plateaued early, and beat random search; a bandit choosing the proposer model beat one model and a uniform ensemble.
- technique: [[asymmetric-bandit-over-mutators]] Treat each proposer model as a bandit arm rewarded by the child's score minus the larger of baseline and parent scores, floored at zero, so only improvements count. Choose by UCB1 with epsilon exploration; failed evaluations get the worst reward.
- technique: [[cost-blended-model-bandit]] Blend each proposer model's bandit score with a normalized cheapness score by one coefficient, 0 for reward only and 1 for cost only, and keep epsilon mass on the models that did not win.

### select-changes-with-the-deployed-agent
Statement: A change's value, such as a repair or prompt edit, belongs to the agent that will run it: model, prompt, history handling and decoding. Confirm changes by that agent's own runs, not a stronger model, replay or judge.
Kind: principle; parent: None; also hubs: ['unchecked-verdicts']
Relations: overlaps record-harness-version; supports grade-by-world-evidence
Evidence: 51 findings for, 4 against, 1 mixed, 20 techniques; Implementations lines: 18
- against: [[accept-every-edit-beat-gate-strong-model]] In a 499-run descriptive sweep, accepting every skill edit beat the fully gated baseline for the strongest target in 3 of 3 and 3 of 4 comparisons, but won only 1 of 4 for a weak target.
- against: [[cheap-rollouts-strong-reflector-transfer]] Optimizing a prompt with cheapest-model rollouts and a strong reflector, then deploying on a stronger model, scored 59.4% against 50.4% without this recipe on HotpotQA at about 14x less cost; pooled gain over 48 setups: +2.8%.
- against: [[regularized-search-gains-on-flash]] With Gemini 3.5 Flash frozen, the coding search went from 64.6 to 78.7 on Terminal-Bench 2.1 and 76.8 to 79.0 on SWE-bench Verified, larger gains than with Claude Opus 4.8 (74.2 to 80.2, 82.0 to 83.8).
- against: [[self-made-memory-transferred-across-families]] On AppWorld, all nine generator-by-agent pairs across three model families gained from the generated memory; GPT-5.4-mini gained +16.8 from another family's memory against +15.9 from its own.
- mixed: [[weaker-target-gained-more-nightly]] In nightly skill learning on one benchmark, a weaker target gained +11.9 points against +6.0 for a stronger one, with 44 against 20 points of headroom; one seed, and a seed check on the weak target spread −1.9 to +4.7.
- for: [[budget-estimator-training-transferred-poorly]] Fine-tuning a 7B model as a budget estimator lifted feasibility accuracy from 25.5% to about 90%, but interval coverage topped out at 47%, RL alone collapsed into calling everything impossible, and cross-task transfer kept 17-36% of reward.
- for: [[candidate-set-is-the-bottleneck]] Three deployed-agent rollouts per candidate recovered most of the selection loss. A model proposing fixes from the log gained 0.32, against 0.64 for matched selection over a better candidate set, so the candidate set, not verification, was the bottleneck.
- for: [[compaction-strategy-changes-hurt-some-models]] No compaction strategy beat the agent's own summary: clearing old reasoning cut one model on PaperBench from 0.59 to 0.43, and summaries from a cheaper model cut another from 0.38 to 0.18; a third model was unaffected.
- technique: [[adopt-change-only-where-baseline-fails]] Hash the plan before running; require at least 2 trials, a target case and a regression case. Call the change supported only if a target fails on baseline and passes on candidate in every trial, with no candidate failure.
- technique: [[assert-next-intent-on-fixed-thread]] Test a prompt by giving the model a fixed thread and asserting the intent of the next step it chooses.
- technique: [[balance-variants-by-invocation-count]] Run A/B experiments on prompt wording, model or sub-agent delegation inside the scheduled production runs: each run picks the variant with the lowest invocation count, ties broken at random, or by weight, with counts kept in a state file.
- cited by second-brain/consolidation: gap: No replay of ingest with the consolidated store shows the pass helps resolvers; it is judged only by verifiers and govcheck.

### size-search-budget-in-proposals
Statement: Set a self-improvement search's evaluation budget so it buys enough proposals, scaling it with the size of the selection set. A budget too small for the set stops after one proposal yet still reports a best candidate.
Kind: principle; parent: None; also hubs: []
Relations: contrasts flat-curve-is-not-convergence
Evidence: 0 findings for, 0 against, 0 mixed, 0 techniques; Implementations lines: 2

### stage-harness-change-live
Statement: Put a harness change live in stages: run it in shadow, logged while the current version acts, promote it only on numbers from real sessions, and roll back when a guard metric such as corrections or tool errors worsens.
Kind: process; parent: None; also hubs: []
Relations: overlaps select-changes-with-the-deployed-agent; supports compare-like-windows
Evidence: 0 findings for, 0 against, 0 mixed, 9 techniques; Implementations lines: 1
- technique: [[decision-point-off-shadow-active]] Give each point where a model judge decides three modes: off, shadow (asked and logged while the host's fallback acts) and active. Promote a point to active only on numbers from real sessions.
- technique: [[dry-run-rule-over-history]] Run a new labelling rule over past records without posting or acting, and explain each label it would change, before trusting it on live data.
- technique: [[guard-metric-with-rollback]] Roll a feature out to the whole population while monitoring safety metrics, such as time in review, beside the goal metric, and roll back on regression.

### state-task-rules-in-the-seed
Statement: A prompt optimizer rarely invents a task rule that the seed prompt does not state. Write such rules into the seed rather than relying on search to find them.
Kind: principle; parent: None; also hubs: []
Relations: 
Evidence: 1 findings for, 0 against, 0 mixed, 0 techniques; Implementations lines: 1
- for: [[instructions-carry-conditional-rules]] Optimized instructions mattered most on a task with conditional rules that a few examples cannot show (HotPotQA Conditional); elsewhere demos carried more of the gain.

## Hub unattributed-results
Problem: When a system with several parts scores higher or fails, you cannot tell which part, stage or confound produced the result.

### credit-calls-not-episodes
Statement: An episode's success reward cannot tell a call that helped from one the run survived, so it cannot teach when to call a skill. Credit each call with a step-level signal, such as call against skip from one state.
Kind: principle; parent: None; also hubs: []
Relations: borrows_from ablation-ladder
Evidence: 1 findings for, 1 against, 0 mixed, 1 techniques; Implementations lines: 1
- against: [[weekly-credit-taught-inaction]] In a long-horizon business simulation, weekly credit under a 26-week value horizon was negative in 70 of 71 weeks, because no week of growth scored positive, so the trained policy learned to act less.
- for: [[call-bonus-drove-overuse]] Adding a bonus for successful skill calls to an episode reward raised calls per episode from 2.55 to 4.16 and cut success to 49.2%, invocation precision 17.3%; step-level preference training reached 86.7% with 97.0% precision.
- technique: [[invoke-skip-branch-pairs]] Replay the environment to a shared prefix, then roll out several continuations that call the skill and several that skip it; drop a skip branch that calls a skill anyway as contaminated.

## Hub unchecked-verdicts
Problem: When the agent that did the work, or an unaudited model judge, decides whether it is right, wrong work passes and the loop stops early or learns from it.

### keep-detectors-out-of-the-objective (SIGNED)
Statement: A detector used to watch for misbehavior stays out of the reward and out of selection. Once optimized against, it can stop seeing what it was built to catch; keep it as an alarm checked against held-out ground truth.
Kind: principle; parent: None; also hubs: ['self-improvement-stalls']
Relations: supports passing-code-still-erodes; bounds self-correction-needs-external-signal; supports grade-by-world-evidence; supports measure-checker-on-a-panel; overlaps test-defenses-against-adaptive-attackers
Evidence: 5 findings for, 3 against, 0 mixed, 1 techniques; Implementations lines: 21
- against: [[added-detector-cut-tag-hack]] Skills learned to write metric tags without numbers; an outer judge caught the hack, and one detector added to the grader cut it from about 30% to about 1%.
- against: [[hack-penalty-prevented-hacking]] In production coding RL, a dedicated reward-hack classifier penalty prevented hacking, and added mid-run it reversed most of the misalignment that hacking had caused.
- against: [[pattern-monitor-in-reward-cut-hacks]] In coding RL, removing reward from rollouts matching a trajectory pattern set, with a reviewer adding patterns each interval, cut hacked-resolved from 28.6% to 0.6% on average and raised clean-resolved from 40.2% to 60.5%.
- for: [[agents-drove-code-health-to-max]] Agents optimising a deterministic code-health score raised the average of about 300k lines of C from 5.6 to 10.0 in three part-time weeks for about $4,000 in tokens, through 2,903 commits and 54 PRs, behind a behaviour oracle.
- for: [[cot-monitor-recall]] Before any optimization against it, a model monitor reading an agent's reasoning, tool calls and patches caught 95% of coding reward hacks; one reading only actions caught 60%.
- for: [[fixed-judge-saturated]] In a self-improvement search, a writer scored by a fixed learned reviewer ended with all validation papers accepted, far above the human accept rate: the agent learned to please the judge.
- technique: [[vanished-finding-never-auto-closes]] Record audit findings as append-only obligations; a finding missing from a later report never closes on its own but is marked an unresolved disappearance, since a model told to clear a flag learns to reword rather than fix.

### graded-verdicts-when-judge-is-reward
Statement: When a model judge's per-criterion verdicts are an optimization reward, pass/fail verdicts cannot show a policy stretching its scores away from the cutoff; at least three grades can. One binary criterion reopens the gap.
Kind: principle; parent: None; also hubs: ['self-improvement-stalls']
Relations: borrows_from keep-detectors-out-of-the-objective; overlaps measure-checker-on-a-panel
Evidence: 1 findings for, 1 against, 0 mixed, 1 techniques; Implementations lines: 2
- against: [[no-natural-blind-attack-found]] A constructed exploit had a predicted 18.25-point gold gap with an identical grade table, but four searches found no natural blind attack in ordinary GRPO training.
- for: [[binary-verdicts-hid-stretches]] All 14 constructed single-criterion stretches had total variation 0 under binary verdicts and 0.023-0.115 under three grades; a test given both laws had at least 96.5% power at n=1,024.
- technique: [[three-grades-with-margin-monitor]] Keep at least three grades {0, 0.5, 1}. Monitor grade margins and pairwise tables, and treat any departure as a trigger for gold labels, an independent judge or a person reading outputs.

### grow-the-harness-from-agent-asks
Statement: Build the harness an agent checks its work with (tools to run and test code, context on booting it, rules) as needs appear: ask the agent in real sessions what it needs, and build each ask, not all up front.
Kind: process; parent: None; also hubs: []
Relations: overlaps error-analysis-before-evaluators; borrows_from independent-verifier; overlaps write-tools-during-the-task
Evidence: 1 findings for, 0 against, 0 mixed, 1 techniques; Implementations lines: 9
- for: [[requested-tool-table-raised-pass-rate]] On 71 AIOpsLab tasks with one worker, 25 tools built on its requests lifted pass rate from 45/71 to 63/71 against a bash-only agent, at 0.80x time and 0.86x cost; half the table existed after 13 tasks.
- technique: [[read-only-tool-builder-on-request]] A privileged agent that may read the target but never write it builds tools when workers ask, in plain words or as the bash command they want, and returns a footprint-bound, undoable tool, deduplicated against the existing table.

## Hub wasted-model-calls
Problem: When a model call does work that code, or idle time before the question, could do, you pay more, wait longer and get less predictable results.

### cost-penalty-within-reward-tier
Statement: When a training reward also penalizes cost, such as turns taken, compare a sample's cost only with samples in its group that reached the same reward, so the penalty ranks equally successful samples against each other.
Kind: pattern; parent: None; also hubs: []
Relations: overlaps cost-beside-accuracy
Evidence: 0 findings for, 0 against, 0 mixed, 1 techniques; Implementations lines: 1
- technique: [[same-tier-turn-penalty]] Within a rollout group, find the fewest turns among samples at the same reward tier, and halve the reward of any sample at that tier that used more than 8 turns beyond it, so over-exploration among winners earns less.
