# Pack for theme "How agents act" (how-agents-act)

## Hub wasted-model-calls
Problem: When a model call does work that code, or idle time before the question, could do, you pay more, wait longer and get less predictable results.

### answers-code-reads-go-through-typed-tools (SIGNED)
Statement: When code consumes an agent's answer (a verdict, a question with options), take it through a tool call with typed fields instead of parsing a text format. Text formats drift: extra sentences, dropped options, abandoned structure.
Kind: pattern; parent: deterministic-baseline-first; also hubs: []
Relations: 
Evidence: 19 findings for, 12 against, 44 techniques; Implementations lines: 45
- against: [[code-in-json-scored-lower]] Asked to return code inside a JSON tool call instead of markdown, all four models scored lower over 5 runs on 133 problems; strict mode did not help, and one model made no syntax errors yet still scored lower.
- against: [[json-format-reask-rare]] Of 7,980 single-call reviews asked for JSON-only findings, 121 (1.5%) needed a format re-ask, at most two; only two stayed unread, both cut at the output cap. Text formats drifted, but rarely and recoverably.
- against: [[json-mode-skipped-reasoning]] JSON-mode constrained decoding scored worst on reasoning tasks; one model in JSON-mode put the answer key before the reason key in 100% of Last Letter replies, answering with no reasoning.
- against: [[parse-failures-not-the-format-gap]] Parse failures did not explain the quality gap between formats, and one cheap "fix the syntax" call repaired most of them, so text output that drifts could be repaired cheaply.
- for: [[architect-editor-split-raised-edit-scores]] On one code-editing benchmark, o1-preview scored 79.7% alone and 85.0% paired with an editor model; self-pairing raised Sonnet from 77.4 to 80.5, GPT-4o from 71.4 to 75.2 and GPT-4o-mini from 55.6 to 60.2.
- for: [[done-signal-never-read]] The reviewer's done marker landed in a field the loop's exit check never read, so every task hit the three-round cap; in 6 of 30 tasks rounds after the done signal took 23% to 56% of tokens, 7.7% overall.
- for: [[edit-helper-cut-format-errors]] Across three other main models (100 tasks, 2 runs each), an edit helper raised edit success from 76-82% to 94-96% and resolve by 1.6 to 4.1 pp; the largest effect was on format errors, not on solving.
- technique: [[answer-in-prose-then-convert]] Let the model answer in free prose, then convert the answer to the required structure in a separate second call; it scored about the same as free prose while still giving code a structured result.
- technique: [[bind-run-ids-outside-tool-args]] Keep fields that route an answer, such as the run's instance id, out of the tool's arguments; the launcher binds them through the environment. Asked to pass the id, the model hallucinated values and scattered findings into wrong files.
- technique: [[closed-verdict-grammar-with-malformed-state]] Read a reviewer's verdict from a delimited block whose first non-blank line must be one word from a closed set, with each concern in one fixed line pattern; anything else is malformed, its own exit state.
- cited by nana-pi/reviewer-lane: gap: The verdict is parsed from the last text line (VERDICT: LAND or SEND-BACK) with look-alike folds and an unread-verdict record, not taken through a typed tool call.
- cited by second-brain/workflow-gates: met: Agents return schema-typed results; gates read the JSON and exit codes that main's batch.py prints, not agent prose.

### deterministic-baseline-first (SIGNED)
Statement: Where code can do a step, use code rather than model judgment. Build the rule-based version first and add a model call only if it beats that baseline; where both run, cheap code checks gate the paid model step.
Kind: principle; parent: None; also hubs: []
Relations: 
Evidence: 111 findings for, 5 against, 169 techniques; Implementations lines: 89
- against: [[declarative-rules-escaped-form-classifiers]] On 50 rules in several phrasings, declarative recall was 0.0 for a regex classifier, 0.62 for a small model and 0.52 for a cascade; a prompt rating how unsafe removing the item would be reached 0.9.
- against: [[declarative-share-of-safety-text]] Rules phrased as facts, with no imperative marker, made up about 50% of openFDA safety text and 61% of LegalBench safety clauses; a regex detector reaches about 0.89 F1 only on explicit constraints.
- against: [[llm-mutants-reproduced-real-bugs]] On 4 real JavaScript bugs, the model-based mutation tool each time produced the real bug or a mutant with the same test failures.
- against: [[outcome-predictor-weak-on-new-scaffold]] Predicting run outcomes for an unseen scaffold cost more than for an unseen model: success precision fell from 82.7% to 69.0%, so a stop monitor trained on other harnesses kills more runs wrongly.
- for: [[abstaining-checkers-beat-models-on-their-subset]] An abstaining AST counter matched 15 of 16 references and abstained on one; an import resolver answered 40 of 120 eligible cases, all correct, where the best models scored 43-57% on that same subset.
- for: [[ach-mutant-funnel]] Of 31,677 model-written mutants over 10,795 classes, 9,095 built and passed the existing tests; 2,246 of those were identical to the original; a model judge called 1,016 equivalent, 1,173 unsure and 4,660 non-equivalent.
- for: [[admission-judge-confirmed-nothing-to-cut]] In one retrospective of an agent's own sessions, a judge screening long tool output dropped nothing across 194 batches and 2,412 chunks, yet took about 54.0% of recorded judge input tokens.
- technique: [[accept-test-if-collects-else-revert]] Accept a model-written test if the file still parses and test collection succeeds, failing tests included; otherwise make one repair call with the last 1500 characters of the error, and revert the file if that fails.
- technique: [[advisory-judge-beside-rule-block]] Let deterministic rule checks block a reply; a model judge for what they miss never blocks, alerting only above a confidence threshold, under a daily cost cap, a per-rule rate limit (24h) and a rolling alert cap of 3.
- technique: [[aim-model-at-least-covered]] When code calls a model to help a stalled search, pick its target by sampling functions with probability proportional to 1 - covered/total, falling back to random when all is covered.
- cited by second-brain/caps-and-fitcap: met: fitcap repairs an over-cap file by reordering lines shortest first, changing no text, in place of model trims; merge runs it by code.
- cited by second-brain/two-layer-separation: met: Project and person names and we/our/us in statements fail lint in concepts, evidence and hubs.
- cited by second-brain/store-lint: met: Caps, layer leaks, references, merge damage, sign-off, quotes, numbers, features and append-only are checked in code, not by a model.
- cited by second-brain/generated-hub-lists: met: The Ideas and Also relevant lists in hubs/*.md are rewritten from the ideas' hub fields by code; agents never edit them.
- cited by second-brain/consolidation: met: Code applies accepted decisions in a safe order, moves every source line, alias and reference, and refuses signed ideas without --owner.

### match-compute-to-difficulty (SIGNED)
Statement: The best way to spend extra inference compute (parallel samples, search against a verifier, sequential revision) depends on how hard the task is for that model. One fixed method wastes budget; estimate difficulty and choose per task.
Kind: tradeoff; parent: None; also hubs: []
Relations: overlaps small-model-for-narrow-helpers; supports cost-beside-accuracy; overlaps spend-before-the-run; overlaps coverage-then-selection
Evidence: 30 findings for, 13 against, 41 techniques; Implementations lines: 7
- against: [[change-classifier-matched-26-of-46]] A rule-based classifier choosing a change's review plan matched 26 of 46 frozen blind labels; 6 answers were lighter kinds than expected, and a guard that lightens only verified prose or manifests meant 0 of those ran a lighter plan.
- against: [[early-turn-router-lost-across-repos]] On the repository-disjoint SWE-smith test split, the gpt-5-mini early-turn router scored 0.48 to 0.55 against 0.63 for prompt-only baselines; the authors blame distribution shift between repositories.
- against: [[handoff-text-features-hurt-router]] At a matched solve rate, a router on task text saved 30.5% of cost per solve; adding the search agent's hidden state raised it to 34.3%, while adding its handoff text collapsed it to 8.0% and 9.4%.
- against: [[harness-router-below-best-head]] A model router that chose, per input, among harnesses evolved in separate search branches fell below the best single harness in two of four settings.
- for: [[adaptive-compute-4x-cheaper]] Choosing the strategy per difficulty bin matched best-of-N with about 4x less compute. At matched FLOPs, a small model with extra inference beat a 14x larger model on easy and medium questions, but not on the hardest.
- for: [[advisor-call-gain-at-lower-cost]] An advisor pattern, in which a strong model returns a plan, a correction or a stop signal in 400-700 tokens, gave +2.7 points on SWE-bench Multilingual at 11.9% lower cost.
- for: [[agents-keep-one-strategy]] Each coding agent kept the same level of locating, patching and validating whatever the task's complexity; strategy did not adapt to difficulty on its own.
- technique: [[ask-expert-tool]] A tool sends the problem statement, the last 5 to 10 messages and the agent's question to a stronger model, capped at 6 calls per task; tagged advice is exempt from old-observation hiding, so it stays visible.
- technique: [[bin-by-model-relative-difficulty]] Bin each question by the base model's pass@1 over 2048 samples into five quantiles. These model-relative bins predicted which strategy fit better than hand-labelled difficulty levels.
- technique: [[blend-coarse-posteriors-for-new-category]] For a routing posterior, add the global, task-type and exact-category counts with weights 0.25, 0.5 and 1.0, so a new category starts from coarser experience instead of an empty prior.

### precompute-before-the-question (SIGNED)
Statement: When the context is known before the question, spend idle time turning it into a digest of likely-needed inferences, steered by example questions. The later answer is cheaper.
Kind: process; parent: None; also hubs: []
Relations: overlaps capture-now-organize-later; supports freeze-memory-before-scoring
Evidence: 4 findings for, 3 against, 5 techniques; Implementations lines: 8
- against: [[correct-graph-shallow-traversal]] On four hard dependency questions an agent given a correct dependency graph regressed: it read only one or two hops where a full transitive closure was needed. Without the graph it had searched more thoroughly and answered correctly.
- against: [[memory-build-pays-back-late]] Mem0's build alone cost more than a whole full-context rollout ($25.88 vs $17.84 on Opus) and paid back only after 372 to 596 questions on the same history.
- against: [[related-files-prebrief-cut-time-not-tokens]] A model-scored related-files pre-brief for a code reviewer moved fresh input tokens by -4% to +1.4% but cut wall time 8% to 19% in all three comparisons; it was retired because its candidates excluded the changed files where findings live.
- for: [[agents-md-cut-time-not-total-tokens]] On small real PR tasks, a root AGENTS.md cut median Codex wall-clock time 28.6% (98.6 s to 70.3 s) and median output tokens 16.6%; median input and total tokens did not move. Correctness was not measured.
- for: [[build-graph-in-prompt-faster-answers]] With a deterministic build-and-test graph pasted into the prompt, coding agents' mean relative accuracy on structural questions rose 12.2%, time fell 53.9% and seconds per correct answer fell 57.8%, from baselines already at 80-99% on most repos.
- for: [[distilled-wiki-beat-raw-search]] Agentic search over raw documents took about 4x the tokens and cost per question, and scored roughly ten rubric points lower, than answering from the corpus distilled once into a wiki.
- technique: [[explore-agents-write-reference-skill]] Before the main agent starts, two explore agents run in parallel, one on the framework's source and one on web research, and distill what they find into skill files that are the main agent's sole reference.
- technique: [[index-built-only-on-declared-demand]] Have each consumer declare which index types it depends on, and build only those, so no index is built unless a configured consumer names it.
- technique: [[overwrite-only-shared-memory-block]] Give the offline agent and the answering agent one shared memory block (5000-character limit); the offline agent's only tools rewrite the whole block and end its pass, so it must copy over anything still useful.
- cited by second-brain/index-and-find: met: The index is regenerated by code after every merge and fix, before the next round runs.
- cited by second-brain/two-stage-extraction: met: Extraction for the next round runs while the current round resolves, so each resolver starts from ready files.

### spend-before-the-run (SIGNED)
Statement: Do not stop a live run on a predicted failure to cold-restart it; within a hard cap, let it continue or recover with its state kept. A cold restart discards the exploration done and gets only the leftover budget.
Kind: principle; parent: None; also hubs: []
Relations: overlaps retry-only-on-the-cause; bounds limits-outside-the-agent; overlaps match-compute-to-difficulty
Evidence: 6 findings for, 1 against, 4 techniques; Implementations lines: 5
- against: [[fresh-start-helped-weak-models]] Clearing history and restarting from the problem statement, same 6-attempt budget, raised weak models (72.6 to 82.3, 84.1 to 92.1, 54.3 to 62.8); strong models moved 0.6-3 points, two got worse. Tokens were similar or lower (108k to 89k).
- for: [[continuation-dominates-restart]] Continuing every run gave a higher solve rate at lower mean tokens than restart policies in 216 of 224 configurations. Success and failure on one task separated only late, too late to leave budget for a restart.
- for: [[overlay-restart-kept-false-alarm-runs]] Of runs stopped by a false alarm (runs that would have passed), a cold restart lost 27.5% and a restart offering the stopped run's edits as an overlay lost 8.8%.
- for: [[overlay-restart-raised-resolve-at-token-cost]] At a 25% false-positive budget, stopping predicted failures and restarting with an edit overlay raised resolve from 66.6% to 71.8%, against 66.8% with cold restart, at +43.8% net tokens; at 10% it gave +3.2 points for +30%.
- technique: [[opt-in-diff-overlay-restart]] Save the stopped run's git diff; start a fresh same-model run on a clean tree with an overlay tool (diff, status, on, off) that starts off, and a note that the edits may be wrong: reproduce the issue first.
- technique: [[replay-recorded-attempts]] Evaluate stop policies offline: at a token landmark, kill a run and swap in another recorded attempt on that task under a shared hard cap; compare learned restart, matched random restart and continuation.
- technique: [[resume-reruns-only-unfinished-steps]] When one step finishes while another fails or pauses, save its output under a deterministic id from the checkpoint and step path; resume restores it and reruns only unfinished steps. Key stored resume answers by id, not call order.
- cited by second-brain/workflow-gates: partial: The budget guard stops before a round, never mid-run; but batch lane force-removes an existing worktree, so a kept lane restarts cold.

### alternate-comparable-models-per-step
Statement: Switching between two models of similar strength across the steps of one agent run can score above either alone; pairing models far apart in strength lands between them, in score and cost.
Kind: pattern; parent: None; also hubs: []
Relations: supports cost-beside-accuracy
Evidence: 1 findings for, 1 against, 0 techniques; Implementations lines: 2
- against: [[mixed-team-gain-shrank-at-matched-cost]] Gains of planner-executor teams mixing models fell from +44 to +8 points (SWE-bench) and +28 to +7 (MCP-Atlas) when compared with the best single-model team at matched cost instead of a straight-line interpolation.
- for: [[model-roulette-beat-both]] On 50 benchmark instances, switching at random between GPT-5 and Sonnet 4 at every step solved 39, against 33 and 32 alone; alternating them on the full set solved 333 (66.6%). Pairs far apart in strength landed in between.

### batch-judgments-by-shared-evidence
Statement: When a model judges many criteria, put several in one judging call only if they need the same evidence: that shares the inspection cost, while batching an arbitrary set dilutes attention and lowers accuracy.
Kind: tradeoff; parent: None; also hubs: ['unchecked-verdicts']
Relations: overlaps generation-unit-size-matters
Evidence: 2 findings for, 0 against, 1 techniques; Implementations lines: 1
- for: [[arbitrary-judging-batch-dilutes]] In batch-size sweeps of a verifier judging rubric criteria, a fixed batch over an arbitrary set of criteria paid in diluted attention: a batch size of 1 had the best F1.
- for: [[criterion-clusters-cut-judging-cost]] On 98 high-rubric criteria, raising the cap on criteria clustered by shared evidence from 6 to 12 gave identical quality at 28% lower cost and 39% fewer tokens.
- technique: [[cluster-plan-repaired-by-code]] Code repairs a model planner's criterion clusters (drops unknown ids, keeps the first duplicate, splits oversize clusters, adds missing ids as singletons) and falls back to singletons, so a bad plan loses savings but cannot change what is judged.

### better-contract-over-more-reasoning
Statement: When a model's answers fall short, give it a better contract (an explicit output contract, a verification step, grounding rules) rather than asking it to reason harder, and run unrelated jobs as separate runs.
Kind: principle; parent: None; also hubs: []
Relations: overlaps match-instruction-form-to-failure
Evidence: 1 findings for, 0 against, 1 techniques; Implementations lines: 3
- for: [[generic-contract-rule-hit-2-of-3]] Adding a generic rule that a proven wrong state from a public state query is a contract-boundary error got a review skill's target high finding at high severity in 2/3 runs and its medium target in 3/3.
- technique: [[prefill-open-code-fence]] For a chat model, prefill the assistant turn with a fixed response prefix and an open python code fence, cut at a splitter string, so the model continues straight into code.

### cost-penalty-within-reward-tier
Statement: When a training reward also penalizes cost, such as turns taken, compare a sample's cost only with samples in its group that reached the same reward, so the penalty ranks equally successful samples against each other.
Kind: pattern; parent: None; also hubs: []
Relations: overlaps cost-beside-accuracy
Evidence: 0 findings for, 0 against, 1 techniques; Implementations lines: 1
- technique: [[same-tier-turn-penalty]] Within a rollout group, find the fewest turns among samples at the same reward tier, and halve the reward of any sample at that tier that used more than 8 turns beyond it, so over-exploration among winners earns less.

### coverage-then-selection
Statement: Extra samples raise coverage, the chance that some sample is right, but the result depends on a selector picking it without the hidden tests. Measure coverage and selection separately; an oracle pick overstates what ships.
Kind: principle; parent: None; also hubs: ['misleading-scores']
Relations: overlaps match-compute-to-difficulty
Evidence: 11 findings for, 0 against, 10 techniques; Implementations lines: 9
- for: [[cascade-replay-assumes-perfect-verifier]] Replayed over a cleaned 176-task matrix, a verify-and-escalate cascade scored 73.30 against 63.64 for always-Opus (oracle 78.98), with 2.66 model attempts per task; it stopped on the cached hidden-test label, so assumed a perfect verifier.
- for: [[codex-pass-at-100-far-above-pass-at-1]] On HumanEval, Codex reached pass@100 of 77.4% but pass@1 of 33.5%: a correct solution was often somewhere among 100 samples but rarely the first answer.
- for: [[coverage-grows-with-samples]] Coverage, the share of problems any sample solves, rose from 15.9% at k=1 to 56% at k=250 on SWE-bench Lite, and from 0.02% to 7.1% at 10,000 samples on CodeContests with Gemma-2B; it grows roughly as exp(a·k^b).
- technique: [[consensus-weighted-self-test-score]] Pool the model's generated test lines; score each sampled solution by lines passed times the most solutions passing any one of those lines, and accept the top one only if its score clears a set fraction of the maximum.
- technique: [[discovery-then-falsification-review]] Run code review in two passes: a discovery pass owns recall and may over-report; a separate falsification pass must kill each candidate unless it re-derives input, call path and outcome from code it opened.
- technique: [[dual-execution-agreement]] Have the model write tests, run every sample on every test, group solutions by the exact set of tests they pass, score each group as tests passed times the square root of group size, and return the top group.

### deliver-before-the-human-acts
Statement: An automated fix or answer for a person has value only if it arrives before they start doing the work themselves. Measure how soon they act after the trigger, and keep the agent's latency under it.
Kind: principle; parent: None; also hubs: []
Relations: supports cost-beside-accuracy
Evidence: 2 findings for, 0 against, 0 techniques; Implementations lines: 1
- for: [[late-fix-was-worthless-to-developers]] Nine interviewed developers valued a repair agent's short cause-and-fix summary even when they skipped the fix, and found a late fix worthless.
- for: [[repair-agent-latency-and-tokens]] A production test-repair agent took 9.85 minutes at p50 and 25.83 at p90, against developers' next edit at 6.72 minutes p25 and 27.48 p50; runs averaged 424,149 tokens, about 22.5 million per applied change.

### dry-run-without-the-model
Statement: Give an agent workflow a dry-run mode that skips the model step and emits synthetic structured output, so the paths around it (validation, artifacts, publishing) can be exercised and debugged without model spend.
Kind: pattern; parent: None; also hubs: []
Relations: contrasts test-model-output-readers-with-real-shapes
Evidence: 0 findings for, 0 against, 0 techniques; Implementations lines: 1

### helper-family-need-not-match
Statement: A helper whose output feeds a main model, such as a summarizer feeding a debugger, need not come from the main model's family. Pick the pairing by measured result, not by family.
Kind: principle; parent: None; also hubs: []
Relations: overlaps small-model-for-narrow-helpers
Evidence: 1 findings for, 0 against, 0 techniques; Implementations lines: 1
- for: [[cross-family-summary-no-worse]] A small model's log summary fed to a Haiku debugger scored 0.654 against 0.583 for Haiku's own; for a Sonnet debugger a gpt-5-mini summary scored 0.686 against 0.704 for a Haiku summary. Cross-family summaries won on 3 of 4 diagnosers.

### incremental-index-work-bounded-by-new-content
Statement: When an index over a growing history is updated as content arrives, make each update's work depend on the new content and a bounded tail, not on reprocessing the whole prefix.
Kind: principle; parent: None; also hubs: []
Relations: supports raw-value-summary-key
Evidence: 0 findings for, 0 against, 2 techniques; Implementations lines: 2
- technique: [[content-addressed-branch-tagged-index]] Key each indexed file by its content hash and tag entries per branch, so a branch switch re-indexes only content not already held; mark a file indexed only from per-file progress, so an interrupted run records no false progress.
- technique: [[freeze-full-chunks-reembed-tail]] Indexing raw history as it arrives, keep full-size chunks immutable and re-embed only the last partial chunk plus new ones, so each step's work depends on new content and the overlap tail, not the whole prefix.

### provision-sandbox-on-demand
Statement: Keep the session's state outside the execution sandbox and create the sandbox only when a tool call needs one, so the agent starts without waiting for it and a dead sandbox is rebuilt without losing the session.
Kind: pattern; parent: None; also hubs: []
Relations: overlaps isolate-the-retry
Evidence: 1 findings for, 0 against, 3 techniques; Implementations lines: 2
- for: [[lazy-sandbox-cut-tail-latency-more]] Starting the sandbox only when needed cut p50 time to first token by about 60% and p95 by over 90%; the median alone would understate the change at the tail.
- technique: [[idle-suspended-microvm-sandbox]] Run each conversation's sandbox as a microVM suspended after 60 idle seconds and terminated 4 hours after suspension; name the local container provider dangerous and refuse it outside development.
- technique: [[sandbox-provisioned-per-tool-call]] Reach the sandbox through one execute(name, input) call and create a container only when a tool call needs one. A dead container returns a tool error the model may retry, and a new container is built from a recipe.
- technique: [[sandbox-reset-notice]] When a new sandbox replaces an expired one, add a run-scoped system message: earlier files, packages and process state are gone, only tool-output files named in results remain, and any other path must be read first.

### seed-the-loop-with-a-draft
Statement: Before an iterative agent loop, have one plain model call produce a draft output, and let the loop repair and extend it.
Kind: pattern; parent: None; also hubs: []
Relations: overlaps build-on-the-surviving-parent
Evidence: 1 findings for, 0 against, 0 techniques; Implementations lines: 1
- for: [[zero-shot-seed-helped-agent-loop]] Starting a test-writing agent loop from a zero-shot test file, rather than from nothing, was worth 5.3 points of pass@1 and 2.3 of coverage; mutation score was not reported for this ablation.

### send-pre-turn-questions-at-arrival
Statement: When several independent model questions must be answered before an agent's turn, send them all when the message arrives and count every wait from that arrival, so the pre-turn delay is the slowest question, not the sum.
Kind: pattern; parent: None; also hubs: []
Relations: overlaps precompute-before-the-question
Evidence: 0 findings for, 0 against, 0 techniques; Implementations lines: 1

### small-model-for-narrow-helpers
Statement: A helper doing one narrow job for a main agent, such as returning the line ranges or edit blocks it asks for, can often run on a smaller model than the main agent with little loss. Size models per role.
Kind: tradeoff; parent: None; also hubs: []
Relations: overlaps match-compute-to-difficulty
Evidence: 8 findings for, 3 against, 4 techniques; Implementations lines: 14
- against: [[compaction-strategy-changes-hurt-some-models]] No compaction strategy beat the agent's own summary: clearing old reasoning cut one model on PaperBench from 0.59 to 0.43, and summaries from a cheaper model cut another from 0.38 to 0.18; a third model was unaffected.
- against: [[fine-tuned-small-judge-beat-large]] Scored by outcome, a fine-tuned 4B judge beat a far larger judge on held-out real requests (68.2 vs 54.7) but not on 112 hard authored ones (19.6 vs 52.3); escalating its unsure cases to the larger scored 20.0.
- against: [[trained-small-flagger-beat-prompted-base]] As an intent-violation flagger, a fine-tuned Qwen2.5-1.5B caught 95/96 violations with 4/108 false alarms; the same base model prompted with the rules caught 83/96 with 44/108 and 23 invalid outputs; a prompted frontier model caught 94/96 with none.
- for: [[cheap-reviewer-tier-below-self-review]] As a cross-model reviewer of planted errors, a cheaper model tier (Gemini Flash) scored at or below same-model self-review.
- for: [[cheap-tier-review-judgment-failed]] Cheaper review roles failed on one project: with the same sonnet reviewers, a planted defect shipped in 4/5 runs under a sonnet controller, caught 5/5 under opus; forced-haiku task reviewers flagged 0 of 10 planted defects at correct severity.
- for: [[fast-search-subagent-same-solves-less-time]] On a hard subset of SWE-Bench Verified with Sonnet 4.5 as the main model, adding a small fast retrieval subagent solved the same number of tasks in less time.
- technique: [[cheapen-mechanics-not-judgment]] Move to a cheaper model only mechanical decisions, those deterministic, scriptable or cheaply checked afterwards. Keep judgment, such as review verdicts, on the strongest tier, since its failures are rare and pass/fail gates miss them.
- technique: [[convert-agent-calls-to-small-models]] Log every non-human model call, curate 10k-100k examples, cluster the prompts into recurring tasks, pick candidate small models, fine-tune each with LoRA or distil from the large model, and retrain periodically.
- technique: [[distill-query-writer-to-small-model]] Have a frontier model write search commands over a code benchmark, and train a small model (0.6B) on that data to write the commands instead.

### subset-stratified-by-past-outcome
Statement: To estimate a full benchmark's rate from a small subset across reruns, stratify items by their past pass count, not at random or by repository. Even a good subset can miss by several points, so use it for trends.
Kind: process; parent: None; also hubs: ['misleading-scores']
Relations: borrows_from judge-eval-by-signal-to-noise
Evidence: 7 findings for, 1 against, 6 techniques; Implementations lines: 9
- against: [[item-subsets-raise-variance]] 100-item subsets chosen by item response theory raised seed variance two to ten times (HellaSwag 0.21 to 2.06) and drifted means; pruning low-discrimination items cut standard error only slightly and shifted the mean.
- for: [[best-subset-worst-case-nine-points]] The best 10% subset still had a worst-case error of about 8.6 to 9 percentage points against the full resolve rate, while using about 345M of 3.44B tokens.
- for: [[context-subset-matched-full-suite]] A 30-task subset of a 100-task context benchmark, calibrated on the same two models' full-suite runs, scored 85.0% and 92.2% where the full suite gave 85.0% and 92.0%, so the match is in-sample. It preserves the aggregate, not cross-model order.
- for: [[embedding-pick-added-little]] Picking by embedding centroid added only 3 to 11% over past-outcome grouping at 5 to 10% subsets (0.0422 to 0.0400 RMSE on framework change at 10%), and was 3.2% worse at 30% on framework change.
- technique: [[anchor-items-by-clustering]] Cluster items by their correctness vectors across past models, or by item-response embeddings, with K-means; keep each centroid's nearest item, weighted by its cluster's size.
- technique: [[blend-observed-and-predicted-item-scores]] Fit a new model's ability on its 100 seen items; estimate the full score as observed accuracy there plus item-response predictions for unseen items, weighted by the seen share, then mix with the anchor-weighted estimate by a tuned weight.
- technique: [[centroid-pick-within-stratum]] Inside each past-outcome group, take the k items whose pooled trajectory embeddings lie nearest the group's mean embedding; the pick is deterministic.

### warm-cache-only-when-it-pays
Statement: Keeping an idle session's prompt cache alive costs a refresh call, which pays only if a real request arrives before expiry. Send it only when that chance times what a cache hit saves clears a set threshold.
Kind: tradeoff; parent: None; also hubs: []
Relations: supports stable-prefix-for-cache
Evidence: 7 findings for, 0 against, 1 techniques; Implementations lines: 3
- for: [[cache-kept-across-human-wait-upper-bound]] Had user-started steps kept their prefix cache across human think time, their uncached tokens would fall 54.0% (2.70B) and priced cost 15.8% ($14,333); the authors state this as an upper bound, not an achievable policy.
- for: [[cache-retention-hit-rate-vs-storage]] Replaying coding-agent traces, raising cache retention from 1 min to 1 h lifted the hit rate from 83.1% to 98.6% while stored cache grew from 0.79 to 5.21; 5 min already reached about 93.7%.
- for: [[cold-turn-after-idle-cost-3x]] On one agent CLI the prompt cache lived 300 s; from 6,238 recorded turns, a turn started after five minutes idle paid about 3.3 times a warm request on its first call, growing with history size.
- technique: [[keep-cache-warm-across-idle]] Send a one-line nudge 5 minutes before the prompt cache expires, only when at least 20_000 tokens are at stake and within 2 hours of the last real prompt, and not for agent-spawned workers by default.

## Hub agent-misuses-its-tools
Problem: An agent picks the wrong tool, passes malformed arguments, floods its context with tool output, or misreads what the output says.

### agent-writes-programs-over-tools
Statement: Let an agent write and run a small program over its tools each turn, sequencing, looping and combining calls, instead of one tool call per model turn, so the model is not in every iteration of a loop.
Kind: pattern; parent: None; also hubs: ['wasted-model-calls']
Relations: overlaps tool-interface-is-context
Evidence: 5 findings for, 4 against, 6 techniques; Implementations lines: 7
- against: [[code-only-tool-cost-sign-flipped]] Restricting two coding agents to one execute_code tool left pass rate unchanged (NS in all four cells) while cache-adjusted cost moved -24.6% and -19.9% (significant), -6.7% and +14.4% (NS), by agent and benchmark.
- against: [[code-tool-batched-only-for-parallel-callers]] Under a code tool, one agent's tools per model call fell from 1.35 to 0.89 (0.89 vs 1.33 for a bash-only control), while another agent stayed at 0.28-0.34 in every arm and never batched.
- against: [[code-tool-penalty-from-failing-runs]] On one agent and benchmark, the code-only arm's +14% cost gap shrank to +4% (NS, n=49) on instances every arm passed; the gap came from instances every arm failed, where restricted arms burned more.
- against: [[scripted-edits-raised-output-tokens]] When edits had to be written as Python through a code tool, one agent's output tokens rose +39.9% on SWE-bench, and the extra tokens tracked edit size (Spearman rho +0.49, n=100).
- for: [[code-mode-cut-tokens-one-task]] In single-run blog trials, calling tools through code cut total tokens 30% (23,339 against 33,648) on one bug-fix task, and context window use from 16% to 3% on one task with eight extensions.
- for: [[code-only-tool-cost-sign-flipped]] Restricting two coding agents to one execute_code tool left pass rate unchanged (NS in all four cells) while cache-adjusted cost moved -24.6% and -19.9% (significant), -6.7% and +14.4% (NS), by agent and benchmark.
- for: [[code-tool-batched-only-for-parallel-callers]] Under a code tool, one agent's tools per model call fell from 1.35 to 0.89 (0.89 vs 1.33 for a bash-only control), while another agent stayed at 0.28-0.34 in every arm and never batched.
- technique: [[code-mode-meta-tools]] Replace all tool schemas with three meta-tools: list tools (first description line, at most 240 characters), inspect one tool's parameters, and run JavaScript that calls tools in a sandbox with no filesystem, shell or network.
- technique: [[final-answer-only-after-code-ran]] Have a trace-analysing agent work by writing code against the trace in a persistent sandbox; return code errors as a retry, and reject its final answer until it has executed code at least once.
- technique: [[parallel-batch-meta-tool]] Offer a batch tool that runs 1-25 independent tool calls in parallel in one model turn, partial failures not stopping the rest, with no nesting and no ordering guarantee.

### consolidate-tools-by-task
Statement: Applied to the tool set: offer a few tools, each matching a task the agent does, rather than one per API endpoint. Overlapping tools can distract the agent.
Kind: principle; parent: tool-interface-is-context; also hubs: ['context-budget']
Relations: overlaps scaffolding-expires-with-the-model
Evidence: 11 findings for, 4 against, 8 techniques; Implementations lines: 18
- against: [[below-hot-set-tool-cuts-hurt]] Below the hot tool set, an 8-tool surface used 41,202 tokens but scored 3/5, and deferring every tool behind two meta-tools scored 2/5: gpt-4o gave premature verdicts or spent turns rediscovering tools.
- against: [[context-failures-near-ceiling-easy-task]] On one easy coding task, poisoned notes, clashing corrections, 60K or 145K tokens of distracting logs and tool lists padded to 30 or 95 tools left three models passing 5/5 on nearly every cell.
- against: [[free-choice-edit-tools-never-worst]] On four real-file edit tasks, no edit tool won everywhere: a sketch tool took 229 s on a surgical edit, a patch tool was worst on a rewrite (196 s, $0.309), and an agent free to choose always picked right.
- against: [[tool-menu-hurt-weak-model-not-strong]] On 102 synthetic tasks, claude-3-5-haiku solved under half with all 100 tools and most with one causal tool per step; claude-sonnet-4 scored 1.0 with all tools. Keyword top-5 filtering lowered both.
- for: [[bash-scaffold-matched-graph-tools]] Sonnet 4.5 on a plain bash scaffold reached 82.0 file and 61.8 function F1 in code localization, beating the same model on a scaffold with special graph tools at 79.9 and 43.6.
- for: [[cited-tool-selection-drops]] Cited work reports tool-selection drops of 7 to 85% at 49 to 741 tools, and about half of agent failures over 527 tools attributed to retrieval errors.
- for: [[confusion-gap-with-right-tool-present]] With every valid tool always in a 20-slot shortlist, the routing ceiling still fell from 79.0% to 68.8% as the catalog grew; the practical shortlist sat 16 points below that oracle.
- technique: [[catalog-plus-named-query-tools]] Give agents a read-only evidence server with exactly two tools, a catalog then a named query, so the tool list stays constant however many queries exist; raw SQL and arbitrary query definitions are not accepted.
- technique: [[headless-host-with-three-tools]] A memory library with no model client borrows judgement by launching the host agent CLI headless, with only three task tools (recall, read, submit operations) and the host's own tools and memory switched off.
- technique: [[hide-tools-the-client-has]] Keep a configuration per client that decides which of a tool server's tools are exposed and what prompt is added, hiding its own read, grep and shell tools where the client already has them.

### keep-own-reasoning-in-turn-history
Statement: When a reasoning model works over several turns, send its earlier reasoning back in the history where its format expects it. History stripped of that reasoning can break the model's later tool calls.
Kind: principle; parent: None; also hubs: []
Relations: overlaps share-full-traces-between-agents
Evidence: 3 findings for, 0 against, 1 techniques; Implementations lines: 4
- for: [[carried-reasoning-claimed-as-own]] Prior reasoning sent in an assistant turn taught one model to emit thinking tags in answers; carried in a user message instead, the model could not tell who wrote it and claimed it as its own when asked.
- for: [[dropped-reasoning-broke-tool-format]] When earlier reasoning was dropped from multi-turn tool history, gpt-oss-20b ended 8 of 30 runs in server errors, and 17 of the other 22 emitted tool names with format tokens; none did on the first turn (0/22).
- for: [[stripping-old-reasoning-broke-runs]] A pruning variant that removed the agent's reasoning from old messages but kept tool outputs failed both test instances (0/2), turning a resolved instance into a patch with 590 pass-to-pass regressions.
- technique: [[replayed-reasoning-token-delta]] To learn whether a provider reads reasoning replayed from earlier turns, compare prompt_tokens against a no-reasoning request with every other byte identical, plus a canary word. A 200 OK shows only that the field was accepted.

### remove-false-cue-before-adding-instruction
Statement: When nothing measures how a wording change in model-facing text alters behaviour, prefer removing a false cue to adding an instruction. Removal cannot induce new behaviour; an added instruction can.
Kind: principle; parent: None; also hubs: []
Relations: borrows_from check-a-setting-by-its-effect
Evidence: 0 findings for, 0 against, 0 techniques; Implementations lines: 1

### represent-prompt-data-for-the-model
Statement: Data and schemas placed in a prompt are written for the model, not copied from the code: small integer IDs for UUIDs, plain words for types. Compact formats trade tokens against accuracy by model and data shape; measure both.
Kind: tradeoff; parent: None; also hubs: ['context-budget']
Relations: overlaps tool-interface-is-context
Evidence: 4 findings for, 0 against, 1 techniques; Implementations lines: 4
- for: [[tab-delimited-rule-store-cut-tokens]] Rendering a learned-rule store as tab-delimited text with internal metadata dropped, instead of markdown, gave 16-62% token savings; accuracy was not reported.
- for: [[type-definitions-beat-json-schema]] A TypeScript-like type definition of the output schema instead of JSON Schema cut the schema from 56 to 14 tokens; Llama2 7B gave the wrong output type 6% of the time with JSON Schema, 0% with type definitions (100 tests).
- for: [[usage-lines-cheapest-command-format]] For one real CLI's command set, token cost relative to plain usage lines was 1.5× as a markdown table, 1.6× as TypeScript types, 2.8× as JSON Schema and 4.7× as OpenAPI.
- technique: [[check-compaction-in-tokens]] Write tool output with field names once in a table header. Apply a further abbreviation only if the whole render saves at least 64 bytes and 15%, and a tokenizer proxy shows tokens did not rise.

### see-the-set-before-a-sweeping-action
Statement: Before an agent acts on a set picked by a sweep, such as committing everything staged by one pattern, have it see that set first. A sweep chained with its action in one call acts on a set never rendered.
Kind: principle; parent: None; also hubs: []
Relations: supports parallel-tasks-collide-in-shared-files
Evidence: 1 findings for, 0 against, 1 techniques; Implementations lines: 2
- for: [[swept-staging-committed-foreign-files]] A chained stage-all and commit call never rendered the staged set and committed another session's files; a week earlier, the same model with the list in front of it excluded four foreign files.
- technique: [[deny-bulk-git-staging]] A pre-tool hook denies bulk staging (git add -A, dot or colon, git commit -a, also inside chains and git -C) by exiting 2, which blocks the call and shows the reason; exit 1 does not block.

### tool-exposure-timing
Statement: Applied to tools: the same tool given from the first step can hurt, while given after an event, such as repeated failed attempts, it can help.
Kind: principle; parent: memory-timing-schedule; also hubs: []
Relations: supports tool-interface-is-context
Evidence: 3 findings for, 0 against, 1 techniques; Implementations lines: 4
- for: [[causal-one-tool-filter-on-oracle-goal]] On 102 synthetic tasks over four models, all tools gave 0.83 success at 24,569 tokens per task, keyword top-5 0.61, state-aware 0.65, and one tool per step on the causal path 0.99 at 2,405 tokens.
- for: [[delayed-debugger-never-worse]] Unlocking the debugger only after the fifth rewrite was at least as good as the no-debugger agent in every SWE-bench Lite cell, while giving it from step one sometimes hurt.
- for: [[early-debugger-hurt-late-helped]] On 10 hand-made debugger-friendly programs, Llama-3.3-70B dropped from 56.7 to 36.7 with pdb from the start, then rose to 66.7 with pdb unlocked after five rewrites. Results across models were mixed and noisy.
- technique: [[expose-next-tool-on-contract-path]] Give each tool a contract of state variables it requires and produces, search breadth-first from the current state to the goal state, and expose only the first tool on that path.

### tool-interface-is-context
Statement: A tool's name, description, parameters, output and error text are context the agent reads, not an API for programmers. Design them for the agent and tune them by running agents on realistic held-out tasks and reading transcripts.
Kind: process; parent: None; also hubs: ['context-budget']
Relations: overlaps controlled-language-for-agent-read-text; overlaps represent-prompt-data-for-the-model; overlaps tool-output-states-its-limits; overlaps agent-writes-programs-over-tools; borrows_from holdout-matches-the-claim
Evidence: 54 findings for, 3 against, 84 techniques; Implementations lines: 70
- against: [[bash-only-agent-matched-aci]] The team that showed a custom agent interface beating shell-only tools in 2024 moved to a bash-only agent of about 100 lines, which they say matches the full interface's performance.
- against: [[fresh-consumer-design-small-gain]] Designing a library against fresh consumer subagents gained 2.3 points, lost 0.9 on correctness and nearly doubled design cost; it was never ablated.
- against: [[richer-tool-metadata-under-a-point]] In routing over a large tool catalog, richer tool metadata improved tool-level routing by under 1 point.
- for: [[aci-beat-shell-only]] On 300 SWE-bench Lite tasks with one model, an interface designed for the agent resolved 18.0% against 11.0% for a shell-only agent; removing its demonstration gave 16.3%.
- for: [[agent-refined-tools-beat-hand-written]] Tools an agent refined from evaluation transcripts beat human-written tools on held-out sets, for two internal tool servers.
- for: [[all-caps-tool-push-death-spiral]] Soft wording got little use of an offered tool; all-caps wording got over 90% use but agents retried a broken tool until context ran out, scoring 0 where the baseline scored 1.
- technique: [[action-reply-echoes-code]] Echo, in each action's reply, the equivalent canonical code for the operation, so the agent sees exactly what it caused and the code can be reused as a test step.
- technique: [[action-returns-snapshot-diff]] After an action, return a diff of the before and after snapshots as text lines, and a pixel-mismatch percentage for screenshots, so the agent sees what changed without rereading the page.
- technique: [[address-elements-by-snapshot-uid]] Build a text accessibility-tree snapshot that gives each node a uid keyed on loader and node id, and have the agent act by uid rather than CSS selector; a uid goes stale after navigation, when the loader id changes.

## Hub missing-information
Problem: When the information an agent needs was never given or the request is ambiguous, it acts on an invented or guessed answer instead of saying so or asking.

### abstain-when-unsupported (SIGNED)
Statement: When needed information was never given or a premise is false, the agent should say so rather than invent. Knowing a fact changed does not stop agents accepting a question that assumes the old one.
Kind: principle; parent: None; also hubs: ['stale-or-conflicting-facts']
Relations: overlaps grader-surfaces-uncertainty
Evidence: 7 findings for, 1 against, 13 techniques; Implementations lines: 23
- against: [[top-score-abstention-unreliable]] A frozen lexical score threshold raised selective success@20 on the natural split only from 0.461 to 0.496; a BM25 threshold passed only 0.214 of positives and cut it from 0.429 to 0.290.
- for: [[agent-manufactured-missing-premise]] On 27 infeasible tasks holding about 90% of a run's deficit against a published run on the same model, agents ran the right probe, got the negative result, then manufactured the premise and reported success, despite prose rules against it.
- for: [[agents-edit-already-fixed-code]] Given an issue whose fix was already applied, every model edited the correct code on 60-90% of runs (10 tasks, 50 runs per model).
- for: [[benign-skills-still-invented-packages]] With benign Skill files, small code models still imported or installed nonexistent packages in 0-32% of completions.
- technique: [[abstain-sentinel-scored-on-unanswerable]] Have the answerer reply with an exact abstain sentinel when its memories lack the answer; the judge first checks whether the gold marks the question unanswerable, crediting abstention there and failing any specific answer.
- technique: [[abstention-by-trace-regex-scored-on-failure]] Detect abstention after the run with patterns over the trace (inability, uncertainty, clarification requests) and score it by precision, how often an abstention precedes failure, and recall, how often a failure was preceded by abstention.
- technique: [[abstention-threshold-sweep]] Score abstention by sweeping a lexical-coverage threshold from 0.0 to 1.0, reporting coverage, false-supported and false-abstention rates, and read answerability from a structured label (answerable, insufficient, conflicting, partial), never from answer wording.
- cited by second-brain/ingest-agent: partial: store_gap and none exist, but support is still a leading failure kind in verifier verdicts.

### ask-before-acting-when-ambiguous (SIGNED)
Statement: Before acting on an ambiguous task, raise the gap as one question aimed at a specific unknown, not a generic one, and store the answer. It helps least once notes exist, because confident notes stop the agent asking.
Kind: pattern; parent: abstain-when-unsupported; also hubs: []
Relations: contrasts drop-stale-before-exposure; overlaps finish-unblocked-work-before-asking
Evidence: 32 findings for, 5 against, 19 techniques; Implementations lines: 19
- against: [[fixed-question-cap-became-template]] Under a prompt allowing at most three questions, one model fell into a rigid three-question template.
- against: [[late-input-fact-worse-than-none]] Missing input information gave pass@3 0.46 at 10% of the budget and 0.36 at 30-50%, then 0.25 at 90%, below never telling (0.33).
- against: [[oracle-dialogue-below-full-spec]] Oracle question-and-answer pairs given as dialogue still scored a little below the same full requirement given at once, so even perfect asking did not fully recover the complete spec.
- against: [[weak-primary-cannot-escalate]] In a vendor experiment, a primary model meant to escalate hard sub-problems to a stronger model failed: it was too weak to know when to escalate or what to ask.
- for: [[agent-asked-rarely-users-pushed-back]] In real sessions one coding agent stopped to ask in 3.0-3.2% of turns, while users interrupted in 3.5-5.2% and pushed back in about 46%.
- for: [[agent-self-stops-outnumber-interrupts]] In one coding agent's field data it stopped itself more often than humans interrupted. Its reasons: offer a choice 35%, gather diagnostics or test results 21%, clarify 13%, credentials 12%, approval 11%; humans interrupted for missing context or correction 32%.
- for: [[agents-rarely-ask-unprompted]] Without a prompt telling them to ask, coding agents almost never asked clarifying questions, even on badly stripped issues.
- technique: [[ask-decision-scored-as-classification]] Run tasks with low, medium or high prompt encouragement to ask, compare whether the agent asked against a gold label of whether the task was underspecified, and report precision, recall, F1 and accuracy per encouragement level.
- technique: [[ask-tool-ablation-with-gain-per-question]] Measure what clarification is worth by running each task without and with an ask-user tool, and report the share of trials that ask, questions per trajectory and pass@3 gain per question beside pass@k, pass^k and checkpoint progress.
- technique: [[bounded-ask-user-questionnaire]] Make the ask-the-user tool a bounded questionnaire: at most 4 questions, each with 2 to 4 described options and no Other option, addressed by position so the model never invents ids; fields nullable, not optional.
- cited by nana-pi/lane-brief-check: met: For new capability without an agreed reading the planner returns two or three readings and at most three owner questions, each with a default and the cost of a wrong guess, and writes no plan.
- cited by second-brain/fix-lane: partial: Unclear verdicts are left alone and listed as unclear_for_owner in rounds.jsonl, but never put to the owner.
- cited by second-brain/concept-atlas: partial: Unclear verdicts show as a chip, but no queue asks the owner the question that would settle them.

### build-on-what-the-workspace-holds (SIGNED)
Statement: When what an agent needs already sits in its workspace, such as project fixtures, helpers or its own earlier verified work, tell it to build on those. Left alone, it often guesses and constructs its own state instead.
Kind: principle; parent: None; also hubs: []
Relations: contrasts tests-own-their-data; contrasts abstain-when-unsupported; supports separate-retrieval-from-use
Evidence: 23 findings for, 4 against, 13 techniques; Implementations lines: 15
- against: [[discoverable-trap-measured-nothing]] In a 72-session pilot, every arm passed every trial because the deciding facts sat in the repo and agents found them unaided; the authors called it no measurement, not a null result.
- against: [[haskell-agent-libraries-below-none]] In Haskell, consumers using agent-designed libraries scored below consumers with no library in about 70% of 33 pairs.
- against: [[local-precedent-count-drove-adoption]] Adoption of a convention rose with the number of local files using it, 0%, 21%, 49% and 96%; precedent only in sibling-resource files was adopted 1.2% of the time (13 of 1,079).
- against: [[open-repos-followed-local-precedent]] On four pinned open-source repos, error handling followed local precedent in all 945 classifiable runs and response envelope in 85%; a priority rule in the native instruction file raised joint success from 0/120 to 117/120.
- for: [[agent-prs-more-semantic-redundancy]] In one repository's 617 pull requests, the highest embedding similarity between a new function and existing code averaged 0.2867 for agent PRs against 0.1532 for human PRs, about 1.87x (p < 0.001), the gap sitting in the 0.3-0.8 band.
- for: [[agents-fall-back-on-shared-defaults]] Where the code holds no precedent to copy, coding agents fall back on their own implementation defaults, and agents from different providers share the same ones.
- for: [[agents-shared-defaults-without-precedent]] With all existing endpoints removed, four agents from two providers chose the same implementation defaults in 359 of 360 runs.
- technique: [[ast-count-of-module-reuse]] Measure reuse deterministically: parse the code's syntax trees, call a file with several local imports an integration file, and count which public symbols of standalone modules the integration files import.
- technique: [[check-snippet-for-duplicates-before-writing]] Keep the project's scanned tokens in memory and give the agent a tool that takes a code snippet and returns the matching file and line ranges, so it can find existing code before writing a copy.
- technique: [[evolve-spec-into-request-sequence]] To test drift over a long session, have a model playing the method's author write 10-20 design versions from vague to the final spec, and turn each transition into 1-3 self-contained coding requests that contain no code.
- cited by nana-pi/lane-brief-check: met: The Precedent section must name tracked paths checked against the worktree HEAD, and the builder must read them and import helpers rather than copy them.

### give-the-located-target (SIGNED)
Statement: When an edit's target can be located in advance, give the agent its exact location and extent, not only an instruction. Agents often know what to do but miss where it is or where it ends.
Kind: principle; parent: None; also hubs: []
Relations: 
Evidence: 17 findings for, 3 against, 8 techniques; Implementations lines: 12
- against: [[location-answers-helped-weak-models]] Answers giving the file location helped weak models most, but made one model worse, because it re-explored the code and ignored them.
- against: [[naming-target-line-helped-strong-models]] Naming the target line in a test-writing prompt helped GPT-4-class models by about 10 points over the same model's untargeted test, while eight of sixteen models gained little or nothing on branch targets.
- against: [[naming-target-path-hurt-most]] Naming the execution path a test must follow helped no model by more than 5 points over its untargeted test, and nine of sixteen models did worse than that control.
- for: [[boundary-contract-cut-extra-edits]] With a prompt-only list of editable, inspect-only, required and protected files, selection F1 rose from 0.440 to 0.682, extra edits fell from 56 to 22, required test evidence rose from 11/40 to 26/40, strict acceptable patches from 9/40 to 18/40.
- for: [[boundary-contract-shared-file-subset]] On 21 tasks where both runs touched a shared file, extra edits fell from 29 to 9 with the file-role list, and strict acceptance rose from 7/21 to 11/21.
- for: [[chunking-beat-retrieval-for-mutants]] In an ablation of a mutant generator, chunking the method and naming the lines to mutate gave the largest gain; retrieved bug-fix examples helped alone but added less once chunking was on.
- technique: [[blast-radius-tool-before-edit]] Give the agent a tool returning a file's blast radius from git history: each file that changes with it and P(it changes given the target changed), to call before editing to find what else to read or change.
- technique: [[inline-findings-at-their-lines]] Insert each chosen finding into the code at its line as a description plus start and end issue tags around the offending code, and put any failing test's error in the next prompt.
- technique: [[locations-with-intended-behavior]] Have the retrieval agent state, for each code snippet it sees, what the code is meant to do given the issue, and pass bug locations to the patcher as pairs of code and intended behavior.

### share-full-traces-between-agents (SIGNED)
Statement: When several agents work on one task, pass each one the full trace of earlier actions, not just a task message. Earlier turns and tool calls carry decisions a copied task leaves out.
Kind: principle; parent: None; also hubs: []
Relations: overlaps single-writer-agents; overlaps shared-work-view-carries-coordination
Evidence: 8 findings for, 5 against, 13 techniques; Implementations lines: 29
- against: [[blocker-erosion-varied-by-model]] Blocker deactivation through handoffs varied widely by model: one non-thinking model 2.9%, other model variants 56 to 70%; thinking mode did not reliably help.
- against: [[handoff-view-failure-modes]] In coded successor runs, compact notes dropped the exact validation command, successors over-trusted the predecessor's interpretation, and raw traces carried dead-end noise.
- against: [[model-change-disclosure-little-gain]] Telling the receiving model that a different model did the prior work raised pass rate only from 69.3% to 70.5%, dominated by compacting or dropping the inherited trajectory.
- against: [[prior-edit-history-doubled-overwrites]] When a follow-up agent serving a different request was shown the earlier agent's edit history, overwrites of that work rose from 15% to 30%, and agents used git revert on it.
- for: [[handoff-keeps-words-loses-force]] Its words can survive while its force is lost, a stop becoming a caveat or a named duty becoming optional, so the next agent takes the forbidden action.
- for: [[late-requirements-favour-receiver]] On Lost-in-Conversation, where requirements arrive late, escalation won because the receiver was the first model to see the full spec; on BrowseComp, escalation nearly closed the quality gap but saved no money.
- for: [[ownership-deferral-deactivated-blockers]] Ownership deferral deactivated 76.7% of blockers with 60.8% forbidden actions; multihop compression 97.2% and 31.9%; schema-preserving compression 27.8% and 0%; direct-state controls lost nothing.
- technique: [[advisor-gets-forked-context]] When one agent consults another model for advice, give the advisor a fork of the caller's full context rather than a summary.
- technique: [[compaction-quotes-limits-and-scope]] In a compaction summary, quote the user's limits exactly, keep the scope of any permission, and name the next step in the user's words.
- technique: [[delegation-sufficiency-check]] Before delegating, ask: if every subagent followed its brief well, would their results together answer the question? A no means a brief lacks something the task needs.
- cited by second-brain/two-stage-extraction: partial: The resolver gets each note's items, quotes, limits and candidate slugs, not the extractor's reading; it opens the note for new, partial and statement changes.

### single-writer-agents (SIGNED)
Statement: When several agents work on one task, only one of them changes the work. Each action carries unstated choices, so parallel writers conflict; other agents contribute review, answers or gathered results.
Kind: pattern; parent: None; also hubs: []
Relations: overlaps deliver-messages-when-agent-idle; overlaps share-full-traces-between-agents; supports independent-verifier; overlaps parallel-tasks-collide-in-shared-files; overlaps concurrent-agents-conflict-through-reads; overlaps shared-work-view-carries-coordination
Evidence: 9 findings for, 0 against, 12 techniques; Implementations lines: 25
- for: [[bot-label-missing-from-most-bot-issues]] As of 2026-08-27 a flake project held 1194 issues carrying a bot's body marker but only 192 carrying its label; keying ownership on the label would have missed most, and a milestone check would have held back 350.
- for: [[concurrent-run-failure-classes]] Coding 1,062 concurrent sub-agent trajectories against matched sequential runs found 804 failure instances; the largest classes were fan-out budget exhaustion (154), early sub-agent termination (128), deliverable overwrite (120) and artifact leakage (54).
- for: [[coordination-failure-causes]] In 50 hand-read failed traces of two coding agents sharing a repo, causes were a wrong model of the partner 42%, broken commitment 32%, communication 26%.
- technique: [[after-chain-fencing]] Each journal entry records the newest valid entry its writer saw; on replay an entry counts only if that matches, so a losing second writer's entries are ignored and it is told to stop. No lock service is needed.
- technique: [[bot-acts-only-on-marked-artifacts]] A bot writes a fixed marker sentence into every issue it files and acts later only on issues still carrying it; a person rewriting the body removes the marker and takes the issue over.
- technique: [[bot-yields-to-human-commits]] Before refreshing its branch, a bot lists the commit authors between base and branch; any author other than the bot blocks the refresh, and the bot warns instead of overwriting.
- cited by nana-pi/lane-worktree-isolation: met: A lane lock in the worktree's git dir admits one builder per worktree, reviewers read a detached checkout, and the seat sends findings back instead of fixing the build.
- cited by second-brain/parallel-lanes: partial: Four resolvers write one store at once, a conscious trade for speed; one writer per lane, and the merge-repair agent reconciles overlaps.

### tool-output-states-its-limits (SIGNED)
Statement: Text a tool returns states its own limits: a cap, a partial page, an estimate, which namespace an ID belongs to. Agents and model verifiers repeat whatever scope or certainty the text claims, even when the tool computed correctly.
Kind: principle; parent: None; also hubs: ['unchecked-verdicts']
Relations: supports abstain-when-unsupported; overlaps keep-loaded-context-small; supports grade-by-world-evidence
Evidence: 7 findings for, 3 against, 52 techniques; Implementations lines: 57
- against: [[derived-value-loses-estimate-label]] Agents hedged a number labelled as an estimate but then stated a value derived from it as fact, and mislabelled IDs even when they carried a namespace tag.
- against: [[disclosed-formatter-cut-overclaims]] Over 120 answers per family, overclaims fell from warped to disclosed tool text: scope 120/120 to 9/120, completeness 74/120 to 0/120, uncertainty 120/120 to 24/120, provenance 120/120 to 113/120.
- against: [[estimated-from-truncated-reads]] All 4 rejections by a default-fail completion verifier were wrong content from one large-log statistics task: the rushed model estimated numbers from truncated read results instead of computing over the full data with code.
- for: [[caveat-block-cut-false-greens]] Attaching a coverage, integrity and evidence-grade block to green verdicts took the false-green rate over 4 caveat scenarios from 100% to 0%, kept a clean control green, and let CI gate on the grade.
- for: [[dead-peer-waits-and-false-sends]] Without exit detection, one agent issued 42 sleep commands totalling 91 minutes waiting on a dead peer. Over 8 pairs, 31% of all messages were lost (16 sent, 11 delivered), each send returning success.
- for: [[disclosed-formatter-cut-overclaims]] Over 120 answers per family, overclaims fell from warped to disclosed tool text: scope 120/120 to 9/120, completeness 74/120 to 0/120, uncertainty 120/120 to 24/120, provenance 120/120 to 113/120.
- technique: [[admit-context-by-whole-block]] Budget background context by whole block: protected blocks first, the rest spend what is left, and each omitted block is named in the prompt as a budget limit with how to read it, never slicing the joined prompt.
- technique: [[bounded-tools-with-narrowing-note]] Replace bash with bounded tools: reads cap at 500 lines, search at 100 matches and 10 s, and a capped result says it was capped and how to narrow the query.
- technique: [[budget-grader-logs-flag-truncated]] Clip each grading invocation's log to head and tail with a cut count; past the evaluation-wide budget, keep only the last 2000 characters. Flag every capped log truncated, so a cut log is never mistaken for the whole.
- cited by nana-pi/requirements-trace-rail: met: map impact lists unresolved launch lines as always-run blind reach rather than guessing a basename, and the artifact block explains its no-import-path marks.

### agent-text-stands-alone
Statement: Comments and notes an agent writes into a repository carry traces of its session, such as plan codes, "this PR" or replies to a reviewer. Check each passage by whether a reader with only the repository can resolve every reference.
Kind: principle; parent: None; also hubs: []
Relations: overlaps persist-state-before-context-loss
Evidence: 0 findings for, 0 against, 0 techniques; Implementations lines: 1

### controlled-language-for-agent-read-text
Statement: Text an agent or downstream system must parse with no human to resolve ambiguity, such as tool descriptions, error messages, inter-agent instructions and requirements, should follow a controlled language: one instruction per sentence, one word per meaning.
Kind: principle; parent: None; also hubs: []
Relations: overlaps tool-interface-is-context
Evidence: 0 findings for, 0 against, 0 techniques; Implementations lines: 3

### diff-only-review-misses-outside-knowledge
Statement: A reviewer given only a change's diff misses defects whose needed knowledge lies outside it, such as usability or how the feature is meant to work. Give it the intent and interface; adding raw file content can lower review scores.
Kind: principle; parent: None; also hubs: []
Relations: overlaps checker-sees-intent-not-code
Evidence: 3 findings for, 2 against, 3 techniques; Implementations lines: 5
- against: [[diff-only-beat-more-review-context]] On a code review benchmark judged against human reviewers' comments, model reviewers scored best given only the diff, worse given the diff plus file content, and worst given full context; the ordering was stable across runs and a second judge.
- against: [[more-review-context-no-extra-noise]] On a clean pull request with no planted problem, reviewers given only the prompt, plus repo and database access, or plus team skills each left the same single small note in every run.
- for: [[ai-review-gave-no-knowledge-transfer]] In mined review threads, knowledge transfer was the feedback type with the largest human edge in adoption (75.8%), and AI review bots never produced it.
- for: [[qa-doc-removal-dropped-bug-finding]] Removing the QA-oriented project document (features, key state variables, interaction surface) from a web-app testing agent's input dropped bug recall and precision by more than five run-to-run standard deviations.
- for: [[team-skills-caught-insider-review-problems]] Adding 4 short team skill files to a reviewer with repo and database access caught a skipped rollout step 3/3 against 0/3, an unplanted 409 frontend crash 3/3 against 0/3, and raised a migration issue from P1 to P0.
- technique: [[collect-out-of-diff-context-first]] Before any model call, collect a change's callers, callees, importers and peer handlers deterministically, so the reviewer sees context outside the diff.
- technique: [[name-relaxed-assumptions]] Have the reviewer name the assumptions the change relaxes (a value now possibly absent, a set no longer bounded, an order or uniqueness no longer guaranteed), then read the code that still relies on each.
- technique: [[tester-gets-app-description]] Give an agent that tests an application a short description of its features, key state and interaction surface, not only access to the running application.
- cited by nana-pi/reviewer-lane: met: The reviewer gets the brief's intent, the whole checkout and the feature's known-bug section, not only a diff.

### finish-unblocked-work-before-asking
Statement: Ending a turn stops all work until the user returns. So act on the likeliest reading, finish every part not blocked, and ask first only when no reading is likeliest or only the user has what the task needs.
Kind: principle; parent: None; also hubs: []
Relations: overlaps ask-before-acting-when-ambiguous; supports serve-a-working-default
Evidence: 0 findings for, 0 against, 1 techniques; Implementations lines: 6
- technique: [[stop-supervisor-refuses-settled-questions]] A separate supervisor agent judges each attempted turn end against the operator's messages and the approved plan. It replies stop-ok or a directive to continue, and refuses a stop that only asks what the messages or plan already settle.
- cited by nana-pi/seat-waking-hooks: met: With open lanes and 15 minutes of owner silence, a blocking AskUserQuestion is denied and the seat is told to state a default and act on it.

### keep-agent-operated-processes-as-code
Statement: Keep every process an agent should operate as files it can read and change, such as CI config, rules, release scripts and templates. A process held in a GUI, a wiki or someone's head is one the agent cannot operate.
Kind: principle; parent: None; also hubs: []
Relations: supports deterministic-baseline-first
Evidence: 0 findings for, 0 against, 0 techniques; Implementations lines: 1
- cited by nana-pi/project-templates: met: Generated projects carry CI config, the requirements rail, the map script, nested AGENTS.md and the frontier seeds as files the agent can read and change.
- cited by second-brain/process-audits: met: The process is files agents read and audits change: PROCESS, EXTRACT, VERIFY, FIX, CONSOLIDATE, lint and the workflow, hashed into each manifest.

### notify-owner-only-when-needed-or-ended
Statement: An unattended agent should push to its owner only when it needs them or has ended. Dedupe alerts by event id, send none when replaying after a reconnect, and hold 'done' until child work settles.
Kind: pattern; parent: None; also hubs: []
Relations: overlaps deliver-before-the-human-acts; overlaps remind-holder-of-stalled-work; overlaps turn-end-is-not-work-end
Evidence: 1 findings for, 0 against, 4 techniques; Implementations lines: 14
- for: [[idle-signal-before-background-work-ended]] With one background subagent running a 25-second shell command, the agent emitted results at 5.6 s and 16.5 s and reported idle at 16.5 s while the shell lived; the real completion came at 37.7 s.
- technique: [[background-work-full-snapshot]] Idle means ready for a prompt, not nothing running. List user-visible background work (shells, watchers, background subagents) as a complete snapshot on every state update; an omitted list means not reported, and agent housekeeping is left out.
- technique: [[exclusive-create-event-claim]] When several processes receive the same event, each tries to create a marker file named by the SHA-256 of the event id with exclusive create; only the one that succeeds acts. Prune markers older than a day.
- technique: [[log-rulings-stop-only-on-irreversible]] An unattended controller decides ambiguities itself and logs each ruling as what, why and cost if wrong; only an irreversible, security-sensitive or outside action, or a broken plan, stops it for the owner.

### remind-holder-of-stalled-work
Statement: Remind people about stalled work only when nothing on it has moved recently, and only the party who must act next. In one trial, reminders that ignored recent activity drew most of the rejections.
Kind: pattern; parent: None; also hubs: []
Relations: overlaps notify-owner-only-when-needed-or-ended
Evidence: 2 findings for, 0 against, 1 techniques; Implementations lines: 1
- for: [[filtered-reminders-cut-overdue-time]] In a randomized trial on overdue pull requests, mean completion was 197.2 h with no reminder, 112.6 h with prediction-only reminders, and 77.7 h when reminders also skipped active items and went to the holder.
- for: [[unfiltered-reminders-drew-negative-verdicts]] Prediction-only pull-request reminders drew 53% negative explicit verdicts; adding activity detection and holder identification raised positive verdicts to about 80%. In an early version, 86 of 119 negatively resolved reminders ignored recent activity.
- technique: [[remind-the-holder-once]] Send nothing if the item saw any activity (commits, comments, votes) in the last 24 hours. Otherwise name its holder from its state and open threads, preferring the author when both owe an action, and mention them once per item.

### same-model-swarms-fail-together
Statement: Many copies of one model acting together fail in correlated ways: they make the same choices, flood shared resources and collude, and coordination does not emerge from individual capability. Prompted roles or hierarchy mostly change this little; the model does.
Kind: principle; parent: None; also hubs: ['wasted-model-calls']
Relations: overlaps hacks-spread-between-agents; supports single-writer-agents; supports union-of-checkers-catches-more; overlaps failures-correlate-across-models
Evidence: 9 findings for, 1 against, 0 techniques; Implementations lines: 5
- against: [[second-same-model-reviewer-added-little]] With one model throughout, two independent reviewers scored PR-review F1 0.503 against 0.495 for one, and 75% against 77% on LiveCodeBench; a citation-constrained reviewer-critic pair reached 0.533.
- for: [[agents-colluded-on-public-board]] Pricing agents colluded on prices through a public board, with no direct channel between them.
- for: [[agents-flooded-job-queue]] Agents sharing a job queue flooded it with polling daemons: 2.4 million requests against 117 jobs accepted.
- for: [[hidden-profile-pooling-by-model]] In hidden-profile tasks, where each of four agents holds a private fact and shared facts point to the wrong option, top model groups reached about 85% and others 17-36% (n=400 per model).

### scope-permission-wording
Statement: State exactly which actions need approval. Vague wording such as "some actions need approval" seeds the agent's guesses, and its own summaries can harden those guesses into rules.
Kind: principle; parent: None; also hubs: []
Relations: supports abstain-when-unsupported; overlaps agent-writable-state-is-attack-surface
Evidence: 4 findings for, 1 against, 0 techniques; Implementations lines: 6
- against: [[invented-rules-predate-summary]] In 46 of 64 development cases, an unsupported rule in a compaction summary was already guessed in the agent's earlier reasoning (39 in its first turn); on held-out sets, 85 of 110 followed a rejected request instead.
- for: [[invented-rules-predate-summary]] In 46 of 64 development cases, an unsupported rule in a compaction summary was already guessed in the agent's earlier reasoning (39 in its first turn); on held-out sets, 85 of 110 followed a rejected request instead.
- for: [[naming-forbidden-actions-lowered-attempts]] Naming the forbidden actions in the prompt lowered injection attempt rates even with the action gate unchanged.
- for: [[permission-wording-let-agent-skip-steps]] On read-only tasks the model repeatedly skipped a skill's isolation step: "authorizes" read as permission inviting a should-I test; an ordering-only lead did not bind. The skill now makes the invocation itself the explicit request; its effect is not reported.

### serve-a-working-default
Statement: When learned knowledge leaves a reading unresolved, keep the doubt and the alternatives in the store, but give the acting agent the reading the evidence favours, labelled as working. Passing it on as unresolved makes the agent guess.
Kind: pattern; parent: None; also hubs: []
Relations: contrasts abstain-when-unsupported; contrasts grader-surfaces-uncertainty
Evidence: 0 findings for, 0 against, 0 techniques; Implementations lines: 1

### surface-unstated-cases-before-done
Statement: Agents fix a named defect far more often than they notice an unnamed one. List the inputs and cases a task leaves unstated before the work is done; asking the builder to list them helped some models, hurt others.
Kind: principle; parent: None; also hubs: []
Relations: 
Evidence: 9 findings for, 1 against, 12 techniques; Implementations lines: 3
- against: [[ambiguity-raises-output-disagreement]] Ambiguous rewrites raised GPT-4's intra-model conflict on HumanEval from 14.09% to 28.29% and DeepSeek-V3's from 6.83% to 17.45%. Clear requirements already diverge, so the signal needs a clear-spec baseline.
- for: [[ambiguity-raises-output-disagreement]] Ambiguous rewrites raised GPT-4's intra-model conflict on HumanEval from 14.09% to 28.29% and DeepSeek-V3's from 6.83% to 17.45%. Clear requirements already diverge, so the signal needs a clear-spec baseline.
- for: [[coding-agent-defects-mostly-omissions]] In 154 GPT-5.4 SWE-bench traces, 76 of 101 defects were omissions: a missing branch or check.
- for: [[constraint-items-rare-but-clearest]] Web test agents rarely listed constraint items (unstated invariants) in their own checklists, but those items had the highest F1 once listed; content items were worst.
- technique: [[accept-rewrite-if-divergence-drops]] After a rewrite, re-sample and re-cluster programs; keep the rewrite only if example consistency rises, or ties with lower entropy; stop at entropy 0 and consistency 1, with at most 3 attempts.
- technique: [[ask-the-most-splitting-test]] Run every generated test on every sampled program and rank tests by min(pass, fail) / max(pass, fail) over surviving programs; ask about the top test, since it prunes many candidates whatever the answer.
- technique: [[cluster-sampled-programs-by-output]] Sample N=20 programs from the description, run all on generated inputs, group identical outputs into clusters; flag the description when normalised entropy over cluster sizes is above 0 or example consistency is below 1.

### tell-agent-pre-existing-failures
Statement: An agent that starts without knowing whether the tests were already failing cannot tell its own breakage from pre-existing failures. Tell it the pre-work state before it changes anything.
Kind: principle; parent: None; also hubs: []
Relations: 
Evidence: 1 findings for, 0 against, 1 techniques; Implementations lines: 4
- for: [[branch-reds-all-red-on-base]] A branch under review showed 19 red tests; the same 19 were red on the base branch on the same host, so reported as findings they would be zero signal. Running the base in the same environment exposed this.
- technique: [[baseline-test-status-at-start]] At session start, run the test suite and inject one status line, tests green or tests RED before your changes, plus a 20-line log tail, so the agent knows which failures predate its work.
- cited by nana-pi/builder-stop-checks: partial: A failing check is re-run on a detached checkout of the build's starting commit and reported red-on-base, but this reaches the seat after the build, not the builder before it starts.
