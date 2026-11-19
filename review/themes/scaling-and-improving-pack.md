# Pack for theme "Scaling and improving the harness" (scaling-and-improving)

## Hub work-split-across-agents
Problem: When work is split across several agents, their changes conflict or overwrite each other, they interrupt each other mid-task, or the split costs more without a better result.

### parallel-tasks-collide-in-shared-files (SIGNED)
Statement: When agents work on separate tasks in one repository at once, their changes often conflict at merge, both in source and in shared bookkeeping files (generated docs, ledgers, lockfiles). Keep derived files uncommitted and check the merged result.
Kind: pattern; parent: None; also hubs: ['missing-information']
Relations: overlaps single-writer-agents; overlaps note-what-the-record-lacks; supports bind-check-to-hash; overlaps merge-gate-placement-by-merge-rate; overlaps concurrent-agents-conflict-through-reads; overlaps agent-per-working-copy
Evidence: 23 findings for, 2 against, 36 techniques; Implementations lines: 43
- against: [[additive-same-file-edits-merged-clean]] In a pilot where two real coding agents edited one shared file, they made additive edits that git merged cleanly, so the uncoordinated baseline already scored 1.00; agents also kept to planner-assigned scopes (leakage 0.00, K = 5).
- against: [[agent-pr-conflicts-mostly-source]] In a merge replay of agent pull requests, 84.4% of 1,646 conflicted files were source; without two pairs that held 1,140 of those files, source was 66% of 506.
- for: [[agent-pr-conflicts-often-outside-source]] Two pairs held 1,140 of 1,646 conflicted files in a study of agent pull requests; by pair, 34% of conflicting pairs touched no source file, only manifests, lockfiles, changelogs, READMEs, CI config and agent instruction files.
- for: [[agent-prs-overlap-and-conflict]] Of 33,596 agent pull requests, 79.4% were open while another in the same repository was; replayed pairs conflicted textually 19.8% of the time for one agent (119/601) and 41.7% across agents (48/115).
- for: [[conflict-rate-grows-with-concurrency]] Two concurrent changes in one area had a 5% real-conflict rate and sixteen had 40%; changes only one to ten hours stale still broke main 10 to 20% of the time.
- technique: [[aggregates-rebuilt-from-main]] Nobody merges generated aggregate files by hand: one actor recomputes them from main on every push, so contributors never edit them.
- technique: [[cascade-merge-cheapest-first]] Run git's line merge first and keep a clean result that parses with no duplicate keys; else solve only conflict hunks, then a full tree merge, with a 10 s cap falling back to git.
- technique: [[change-coupling-from-log]] From the git log alone, each file pair in a commit gains a shared revision; coupling is shared over mean revisions of both files, x 100. Check against it a hand-kept list of files parallel work must not share.
- cited by nana-pi/requirements-trace-rail: met: docs/code-map.md and the requirements tree are optional ignored local files; --check renders them in memory and never reads a local copy.
- cited by nana-pi/lane-worktree-isolation: partial: The seat guide serializes lanes sharing AGENTS.md, REQUIREMENTS.md, the seat guide, the shared working section or code-map.config.json, but only as text the seat follows.
- cited by second-brain/parallel-lanes: partial: INDEX and hub lists are regenerated after merge, store text is union-merged and exact duplicate lines dropped; cross-lane duplicate ideas and evidence are left to a merge-repair agent.

### agent-as-tool-or-handoff-by-turn-owner
Statement: Call a specialist agent as a tool when it does a bounded subtask and the caller should keep the conversation; hand off when routing is the workflow and the specialist should own the rest of the turn.
Kind: tradeoff; parent: None; also hubs: []
Relations: 
Evidence: 0 findings for, 0 against, 0 techniques; Implementations lines: 2

### agent-per-working-copy
Statement: Give each agent working in parallel a small subtask in its own working copy and branch, untracked files included, so each result can be reviewed and merged on its own. Copy-on-write clones keep such copies cheap.
Kind: pattern; parent: None; also hubs: []
Relations: overlaps parallel-tasks-collide-in-shared-files; supports fan-out-only-for-separable-work
Evidence: 1 findings for, 0 against, 1 techniques; Implementations lines: 7
- for: [[cow-worktree-disk-cost]] On one macOS repository of 153,607 files, a copy-on-write worktree with untracked files took 75 MiB, against 479 MiB for a plain git worktree without them and 27 GiB with them copied.
- technique: [[worktree-agent-told-to-stay-in-copy]] Tell an agent in its own worktree to work only there, even if other instructions name the main checkout, since an inherited or task prompt naming the project path walks it back. A directive, not a sandbox.
- cited by nana-pi/lane-worktree-isolation: met: Launch refuses unless cwd is the root of a linked worktree on branch feat/<lane>, and re-validates root, git dir and branch before each attempt.
- cited by second-brain/parallel-lanes: met: Each batch and the fix lane run in their own git worktree and branch, merged on their own.

### budget-risk-factors-per-task
Statement: Count the risk factors a task carries, such as agent-written code, handoffs and hard features, and cap how many one task combines. Give risky work a single end-to-end owner.
Kind: principle; parent: None; also hubs: []
Relations: supports small-diffs-for-review
Evidence: 0 findings for, 0 against, 0 techniques; Implementations lines: 1

### busy-agent-input-steered-or-queued
Statement: Input sent to an agent while it works is either steered into the running turn at a safe point or queued for after the turn, and never dropped, even when a steer fails.
Kind: pattern; parent: None; also hubs: []
Relations: contrasts deliver-messages-when-agent-idle
Evidence: 0 findings for, 0 against, 6 techniques; Implementations lines: 7
- technique: [[abort-then-inject-for-send-now]] Where a steer lands only after the running tool finishes, make send-now abort the run first, poll for idle up to 10000 ms, recheck that the message was not cancelled meanwhile, then inject it.
- technique: [[classify-steering-as-plan-diff]] Wrap a user's mid-task hint in an instruction to classify it as add, modify or cancel task, or extra context, and change only the affected plan tasks; a small fast model acknowledges the hint at once.
- technique: [[correction-rewrites-queued-message]] When a user edits or deletes a message, send the correction to every agent the original reached; where the unread original still waits in an agent's queue, rewrite or remove it there, so no turn is spent on the correction.

### cap-parallel-agents-at-the-constraint
Statement: Limiting agent lanes in flight can help through queueing at shared constraints, such as a reviewer, CI runners or CPU; set the cap from the scarcest one, not free slots (inferred from a human-team case).
Kind: tradeoff; parent: None; also hubs: ['wasted-model-calls']
Relations: overlaps parallel-tasks-collide-in-shared-files; borrows_from judge-part-changes-by-whole-run
Evidence: 2 findings for, 0 against, 4 techniques; Implementations lines: 5
- for: [[lower-wip-shorter-lead-time-one-team]] In one nine-person team, lower WIP, pull and small batches went with mean lead time falling from 22.8 to 14.4 working days, development time from 9.2 to 2.5 days, and releases rising from 2 to 16 a month.
- for: [[reservations-slowed-at-sixty-agents]] A shared file-reservation service missed its 5 s p99 budget in a 60-agent swarm, at about 15 s p99.
- technique: [[admit-by-model-on-shared-router]] Per local model endpoint, cap requests in flight and distinct models in flight, so sessions on different models of a router that keeps few models loaded take turns instead of forcing a model load at every step.
- technique: [[count-live-children-for-slots]] Enforce the cap where work launches, counting live work, not status records, in the unit the constraint sees, such as an open worktree whose branch is unmerged (inferred). Counting live child processes suits only one-process jobs.
- technique: [[stagger-launch-behind-leader]] Start the first agent alone; release the others when it produces real model activity, prose or a tool call, or when a stagger delay elapses. A separate cap limits how many run at once.
- cited by nana-pi/lane-worktree-isolation: partial: The roster's lanes line caps building lanes per machine (plus two in planning), and test-locked serializes full suites, but the cap is a set number held by seat text, not derived from the scarcest constraint.
- cited by second-brain/parallel-lanes: gap: Four lanes is a constant, not set from the scarce resource (verifier time, merge repair, token budget).

### concurrent-agents-conflict-through-reads
Statement: Agents acting at once on one live shared system can each succeed yet leave a state no serial order would produce, because one acted on what it read before another's write. Disjoint write sets and fork-and-merge catch only textual conflicts.
Kind: pattern; parent: None; also hubs: []
Relations: overlaps parallel-tasks-collide-in-shared-files; overlaps single-writer-agents
Evidence: 2 findings for, 0 against, 10 techniques; Implementations lines: 5
- for: [[ordered-notices-near-serial-correctness]] On ten hand-built contended pairs, uncoordinated agents passed 13%. MTPO came within 5% of serial correctness, 1.4x faster, about 1.15x serial tokens; 2PL had 0.81 deadlocks per trial, OCC 0.95 aborts and 1.83x tokens.
- for: [[rename-aside-reclaim-double-winners]] With 32 processes over 25 races, reclaiming a stale lock by renaming it aside gave more than one winner in 12 races; a re-check under a second lock gave 0. The rename claims a path, not the state judged stale.
- technique: [[batch-only-read-only-tool-calls]] Batch consecutive calls to tools that are read-only and not exclusive to run at once; run every other call alone, in its original order.
- technique: [[cas-apply-on-frozen-snapshot]] Decide an agent run's next state with a pure function over a frozen snapshot; the executor applies one typed action under compare-and-swap, and a failed swap re-enqueues a fresh pass rather than retrying with stale data.
- technique: [[notify-reader-instead-of-lock]] When a write touches an object another agent already read, append one message to that agent's context naming the object and its new value; the agent judges whether a premise broke and patches only the affected steps.

### coordinate-for-agent-death
Statement: When agents coordinate, any of them can vanish mid-task through context overflow, a crash or a reset. Hold claims as leases that expire and can be reclaimed, and give no single agent a role whose loss stops the rest.
Kind: principle; parent: None; also hubs: []
Relations: supports parallel-tasks-collide-in-shared-files
Evidence: 1 findings for, 0 against, 2 techniques; Implementations lines: 2
- for: [[dead-peer-waits-and-false-sends]] Without exit detection, one agent issued 42 sleep commands totalling 91 minutes waiting on a dead peer. Over 8 pairs, 31% of all messages were lost (16 sent, 11 delivered), each send returning success.
- technique: [[file-reservation-leases]] Coordinate agents in one checkout with file reservations held as leases: a glob, a holder and an expiry, checked with a symmetric overlap test, so a crashed agent cannot hold a lock forever.
- technique: [[peer-liveness-by-expiring-key]] Each agent refreshes an alive key with a 600s TTL every step; a lapsed key means the peer is gone, so a killed agent is detected without its cooperation and told apart from one that exited or has not started.

### deliver-messages-when-agent-idle
Statement: When agents running at once can message each other, hold a message for a busy agent and deliver it as one batch once it is idle, so agents do not interrupt each other mid-task.
Kind: pattern; parent: None; also hubs: []
Relations: contrasts busy-agent-input-steered-or-queued; overlaps single-writer-agents
Evidence: 0 findings for, 0 against, 5 techniques; Implementations lines: 8
- technique: [[ack-required-thread-messages]] Deliver agent-to-agent findings as thread messages with a subject, body, thread id and an ack-required flag; an inbox cursor advances only after a page is handled.
- technique: [[blocking-inbox-tool]] For an agent CLI whose loop cannot be injected into, offer inbox delivery as a tool that blocks server-side until a message arrives (100 to 30000 ms), so waiting on a peer is an idle call, not a busy loop.
- technique: [[inbox-envelope-with-sender-id]] At each turn, inject queued messages from users, agents, systems and webhooks into the prompt in one shape: a JSON envelope with a typed sender id between fixed begin and end markers.

### discount-restated-contributions
Statement: Where many agents earn a shared reward for contributions, a contribution that restates the work it builds on must earn less, or agents are paid for repeating each other.
Kind: principle; parent: None; also hubs: []
Relations: 
Evidence: 0 findings for, 0 against, 1 techniques; Implementations lines: 1
- technique: [[discount-echo-contributions]] Flag a new contribution whose word-level Jaccard similarity to its parent is at least 0.8 as an echo and multiply its reward by 0.3; block exact duplicates among siblings by content hash.

### fan-out-only-for-separable-work
Statement: A sub-agent pays only when the work separates: large reads the caller does not need, complementary parts with clear owners, alternative attempts with selection, independent checking, or measured tool confusion. On small bounded tasks fan-out raises cost and lowers success.
Kind: tradeoff; parent: None; also hubs: ['wasted-model-calls']
Relations: overlaps single-writer-agents; supports cost-beside-accuracy
Evidence: 25 findings for, 5 against, 16 techniques; Implementations lines: 53
- against: [[cheap-worker-orchestrator-scored-lower]] On work larger than any context window, an orchestrator with cheap workers cost about half the frontier model solo, for a lower score; on routine search it paid as tail insurance but reversed on the harder full set.
- against: [[filtered-view-missed-relevant-lines]] A small-model file viewer that returns only query-relevant line ranges had recall 0.94, missing about 6% of relevant lines, which can include the lines holding a bug.
- against: [[scout-handoff-effect-not-significant]] In a paired calibration over 99 tasks, a cheap scout's handoff raised fixers' solve rate by a pooled +1.8 pp (CI −1.0 to +4.5, p=0.40); no handoff contrast was significant, and for one fixer it hurt by 4 pp.
- against: [[two-proposers-no-better-than-one]] At 20 proposals on circle packing, two proposer workers of 10 each did not beat one worker of 20: radius sums 2.3729279721 against 2.4480910215, with 9 and 8 of 20 proposals timing out.
- for: [[batch-judges-by-file-cut-agents]] One judge agent per finding made the judge bill grow with recall; batching judges by source file cut 32 agents to 7 with identical discrimination.
- for: [[concurrent-run-failure-classes]] Coding 1,062 concurrent sub-agent trajectories against matched sequential runs found 804 failure instances; the largest classes were fan-out budget exhaustion (154), early sub-agent termination (128), deliverable overwrite (120) and artifact leakage (54).
- for: [[delegation-lowered-medal-rate]] Delegation to a subagent dropped medal rate from 55.7% to 45.2%, and broadcast plus three parallel workers reached 33.3%; no added orchestration beat the single-session base.
- technique: [[bounded-read-only-search-subagent]] Give a retrieval subagent a fixed small budget, up to 8 parallel tool calls per turn and at most 4 turns (3 explore, 1 answer), and only read-only tools: grep, glob and read.
- technique: [[digesters-keep-raw-traces-from-analyst]] Read-only digester subagents each inspect one trajectory and return structured conclusions; the analyst never reads raw traces and aggregates the digests into failure modes, capability gaps and success habits.
- technique: [[dispatch-hook-adds-symbol-context]] A pre-tool hook on sub-agent dispatch picks code-analysis layers by intent patterns, fetches context for up to 3 symbols named in the prompt, and rewrites the sub-agent's prompt with it.
- cited by second-brain/two-stage-extraction: met: Extractors split only the separable part, reading notes in chunks of 8; they write no store state, and one resolver per lane decides.

### merge-gate-placement-by-merge-rate
Statement: Testing every change before merge returns a failure to the writing agent while its context is alive, but serializes merges. At very high merge rates one company dropped the global lock and tests after merge and before deploy.
Kind: tradeoff; parent: None; also hubs: []
Relations: supports enforce-advice-at-action-points; overlaps parallel-tasks-collide-in-shared-files
Evidence: 0 findings for, 1 against, 1 techniques; Implementations lines: 1
- against: [[place-dependent-reds-passed-pre-merge]] In one repo's 91 main runs, 4 commits failed twice, one test file each; 3 of them had passed a near-full pre-merge run on the same platform, so the failures depended on where tests ran, not on the change.
- technique: [[all-tests-before-merge-no-daily-tier]] Run all tests in the merge queue before merge, with no slow tests left to a daily run, since agents would break those daily tests every day; this needs fast machines.
- cited by nana-pi/land-gate: met: Every land waits for its tip's CI before merging, and red main blocks lands except one naming the newest red run with --fixes-red.

### shared-roster-lets-agents-pick-roles
Statement: Parallel agents can specialize without anyone assigning roles: each keeps its own role file, rewritten only when its work really shifts, and every agent reads a consolidated roster of all roles before planning.
Kind: pattern; parent: None; also hubs: []
Relations: overlaps shared-work-view-carries-coordination; contrasts same-model-swarms-fail-together
Evidence: 0 findings for, 0 against, 0 techniques; Implementations lines: 1

### shared-work-view-carries-coordination
Statement: When several agents write parts of one change, letting each see the others' actual work, such as a shared scratchpad, task list or git remote, can carry the coordination; messages alone do not, and can leave two agents below one.
Kind: principle; parent: None; also hubs: []
Relations: overlaps single-writer-agents; overlaps share-full-traces-between-agents; overlaps shared-roster-lets-agents-pick-roles
Evidence: 3 findings for, 1 against, 3 techniques; Implementations lines: 4
- against: [[prior-edit-history-doubled-overwrites]] When a follow-up agent serving a different request was shown the earlier agent's edit history, overwrites of that work rose from 15% to 30%, and agents used git revert on it.
- for: [[blocking-questions-held-unanswered]] Over 62 timed-out blocking questions, the peer held the message in 58 yet took a median 7 more actions without replying; a longer timeout would rescue 4/61 at 120s.
- for: [[coordination-ablation-sharing-carries-value]] In a one-feature-off ablation over 50 pairs, removing the shared scratchpad cost 16 passes and the task list 11; messaging-only cooperation scored 26%, below coop with git (56%) and team (62%).
- for: [[uniform-frontier-cut-contribution-inequality]] In a live multi-agent knowledge tree, making frontier visibility uniform cut the Gini of node impact from 0.503 to 0.070 and depth-1 concentration from 82% to 21.3%; impact stayed power-law-like.
- technique: [[lead-prompt-integration-hard-rule]] Open a team lead's prompt with a hard rule that integrating members' patches is its job, have it write a plan dividing file regions per feature, and allow submission only after a five-item checklist.
- technique: [[mix-cold-items-into-shared-frontier]] Fill the frontier shown to agents with 70% hot items by impact and 30% cold but alive items (continued 1-2 times, under two weeks old), shuffled so list order does not read as a recommendation.
- technique: [[shared-view-ranking-steers-contribution]] They extend what it shows them, so a view ranked by impact can concentrate their work on a few items.

## Hub self-improvement-stalls
Problem: When an agent searches over its own harness, prompts or code, it finds little real gain, or reports noise or an obvious fix as a gain.

### build-on-the-surviving-parent (SIGNED)
Statement: Under a small evaluation budget, have each new candidate rewrite the best one so far rather than the original. Inheriting the parent can matter more than giving the proposer richer failure feedback.
Kind: principle; parent: None; also hubs: []
Relations: contrasts search-from-an-archive; overlaps seed-the-loop-with-a-draft
Evidence: 2 findings for, 0 against, 1 techniques; Implementations lines: 4
- for: [[diverse-sample-helped-only-seed-reset]] Choosing diverse failures over the first few added +0.061 when each round rewrote the seed, but -0.007 when each round built on the best parent; which failure sample wins depends on what the proposer already holds.
- for: [[parent-inheritance-beat-seed-reset]] Parent inheritance added +0.238 held-out accuracy (one model) and +0.222 (another) over seed-reset; four raw failures with inheritance beat seed-reset with a full clustered summary by +0.157. On public tasks the effect dropped to +0.088.
- technique: [[roll-back-to-best-snapshot]] During prompt optimization, evaluate every n steps; if the mean score falls below the best snapshot so far, restore that snapshot before continuing, so later edits build on the best version, not the latest.

### evolve-the-mutation-instructions (SIGNED)
Statement: Applied to the proposal step: let the instructions that produce mutations evolve with the candidates, since one fixed mutation prompt loses diversity and its gains flatten. Its value is shown only with thousands of cheap evaluations.
Kind: pattern; parent: search-from-an-archive; also hubs: []
Relations: overlaps mutation-reads-the-population
Evidence: 1 findings for, 1 against, 1 techniques; Implementations lines: 5
- against: [[meta-optimized-proposer-mixed]] A second search over the proposer's own settings (MIPRO++) gave mixed results, and is not in the current library code.
- for: [[hypermutation-highest-operator-yield]] On GSM8K, the share of mutations giving a fitter child was 42% for zero-order hypermutation, 26% for lineage, 23% for first-order hypermutation, 12% for direct mutation and 6.3% for Lamarckian. One benchmark only.
- technique: [[guidance-rewrite-rules]] When the proposer rewrites its own search guidance, ban case IDs, answers and validation-specific rules, treat each score as evidence about one implementation, and allow a strong claim only when distinct implementations agree across at least two iterations.

### localize-the-edit-site (SIGNED)
Statement: Applied to choosing the edit: locate the part of the skill or prompt behind a failure by contrasting actions in failing and passing runs, and edit only there. Rewrites from whole-run feedback fix one task and break others.
Kind: process; parent: verbal-reflection-on-failure; also hubs: []
Relations: borrows_from small-shards-localize-failures; overlaps refine-callees-before-callers
Evidence: 3 findings for, 0 against, 4 techniques; Implementations lines: 7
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
Evidence: 7 findings for, 1 against, 17 techniques; Implementations lines: 12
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
Evidence: 2 findings for, 1 against, 1 techniques; Implementations lines: 1
- against: [[size-penalty-cost-little-quality]] Dropping the size penalty from a test-suite search lowered quality by 0.02 to 0.06 and grew suites 1.5 to 2.9 times.
- for: [[min-cost-gate-promoted-fewer]] Swapping the quality-or-cost promotion gate for a minimum-cost gate promoted 3 candidates instead of 11 and ended worse.
- for: [[pareto-search-raised-quality-cut-cost]] Quality-or-cost promotion moved one benchmark from 70.86% to 81.35% quality at $1.17 to $1.01 per task, and another from 56.22% to 62.89% at $0.78 to $0.45, beating a quality-only baseline by 7.5 and 5.6 points.
- technique: [[quality-gated-size-pressure]] Keep the size penalty at zero until the best quality passes a floor (0.85), then let it grow; deliver the smallest suite among those tied for best quality.

### regularize-search-moves (SIGNED)
Statement: A harness search can climb its evolve set while out-of-distribution gains shrink. Keep the edit space open but regulate how the search moves: few edits per candidate, no gain accepted inside run-to-run noise, no added cost without gain.
Kind: pattern; parent: None; also hubs: ['misleading-scores']
Relations: overlaps optimizer-prompts-omit-measurement; overlaps many-comparisons-inflate-the-best; supports holdout-matches-the-claim
Evidence: 18 findings for, 2 against, 22 techniques; Implementations lines: 25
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
Evidence: 3 findings for, 0 against, 2 techniques; Implementations lines: 3
- for: [[evolution-erased-earlier-gains]] Evolving a SWE-bench harness further on SWT-bench dropped its SWE score 100% under one evolver and 98% under another; further evolution on FeatureBench dropped it 29% and 66%. Related task types forgot less.
- for: [[gates-caused-most-forgetting]] Hand-reading 520 trajectories on tasks that flipped from pass to fail: verification conflicts, mostly artifact gates such as rejecting changes outside test files, caused 87.1%; workflow conflicts 8.2%; budget-strategy conflicts 0.6%.
- for: [[one-gate-zeroed-the-harness]] Adding one change at a time to the best SWE harness: a verification gate took SWE from 96% to 0%; a workflow change took it to 66% and raised time 235%; a budget change kept 96% and raised time 79%.
- technique: [[replay-cases-where-changed-skills-fired]] Replay the candidate skill bank on historical cases where the changed skills fired (or the originating cases for new skills), and accept it only if performance holds or improves.
- technique: [[replay-what-the-edit-can-reach]] After a skill edit, replay the past runs that invoked the skill, those whose task text is close to its description before and after the edit, and a few fixed canary runs that use no skill.

### search-from-an-archive (SIGNED)
Statement: When an agent searches over its own harness or prompts, keep varied variants in an archive and draw parents from it, weighting good and little-explored ones, rather than only improving the current best. Whether it beats greedy search is disputed.
Kind: pattern; parent: None; also hubs: ['store-fills-with-the-wrong-things']
Relations: contrasts note-is-a-bet; borrows_from self-correction-needs-external-signal; contrasts build-on-the-surviving-parent
Evidence: 23 findings for, 10 against, 31 techniques; Implementations lines: 22
- against: [[attributable-feedback-beat-search-on-toy]] On a 625-combination task scored only by modules correct, iterative refinement solved 1/3 trials and evolution 3/3 (52.3 iterations on average); given feedback naming each module, iterative refinement solved 3/3 in 3 iterations.
- against: [[behaviour-gated-merge-no-better]] A multi-threshold behavioural merge gate kept every paired result above -10 pp but did not reliably beat no merge (one model: -4.22 on one dataset, -1.45 on another); its thresholds were tuned on the same benchmarks' test regressions.
- against: [[best-of-archive-climbs-on-noise]] Loops whose children were exact copies of their parents reported best scores of 68-70% against a seed at 62.5% (plus or minus 2.8). On its selection set, a best-of-archive score carried about seven points of pure noise.
- against: [[dgm-best-agent-did-not-beat-start]] On SWE-bench Verified, a replication found the Darwin Godel Machine's released best agent did not beat its initial agent, and the original harness leaked failing hidden tests through a leftover pytest cache.
- for: [[archive-beats-greedy-search]] Drawing parents from a varied pool beat greedy choice. An archive reached 50.0% on SWE-bench against 23.0% (latest only) and 39.7% (greedy); Pareto selection gained 12.44% against 6.05% (always-best). No significance tests.
- for: [[attributable-feedback-beat-search-on-toy]] On a 625-combination task scored only by modules correct, iterative refinement solved 1/3 trials and evolution 3/3 (52.3 iterations on average); given feedback naming each module, iterative refinement solved 3/3 in 3 iterations.
- for: [[batched-proposals-faster-and-better]] Proposing several candidates per step and evaluating them concurrently cut prompt-search wall-clock time about 3 to 4x at 16-way parallelism and raised held-out scores at equal budget: LiveBench-Math 68.9% to 72.1%, HoVer 49.0% to 60.0%.
- technique: [[anneal-thompson-toward-greedy]] Multiply both Beta parameters of the parent sampler as the evaluation budget runs out, so parent sampling turns greedy near the end (off by default).
- technique: [[asymmetric-bandit-over-mutators]] Treat each proposer model as a bandit arm rewarded by the child's score minus the larger of baseline and parent scores, floored at zero, so only improvements count. Choose by UCB1 with epsilon exploration; failed evaluations get the worst reward.
- technique: [[batched-reflective-proposals]] Each step, sample several parents from the frontier and several mini-batches per parent, run all reflection calls concurrently, screen each child on its mini-batch, then fully validate accepted children in parallel.

### search-memory-as-tested-factors (SIGNED)
Statement: When a search over programs or prompts keeps memory of past candidates, store named factors each candidate has or lacks, and test each factor's effect on score before steering by it. Free-text summaries of past candidates are the weaker form.
Kind: pattern; parent: None; also hubs: []
Relations: supports search-from-an-archive; borrows_from ablation-ladder; overlaps induce-routines-from-successes
Evidence: 3 findings for, 0 against, 9 techniques; Implementations lines: 10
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
Evidence: 5 findings for, 3 against, 2 techniques; Implementations lines: 5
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
Evidence: 2 findings for, 0 against, 2 techniques; Implementations lines: 2
- for: [[hiding-explored-outcomes-hurt]] Removing counterfactual exploration hurt, and keeping it but hiding its feedback also hurt; random discard at a matched rate did worse, and a one-step model allocator without a strategy could not confidently decline, sending most candidates to full evaluation.
- for: [[learned-allocator-cut-evaluations]] With exploration of skipped candidates, a learned allocator needed 59-82% fewer full evaluations and 61-89% fewer tokens to reach the baseline's final score, scored 8.7-12.0% higher at equal budget, and made 124 vs 75 and 302 vs 150 proposals.
- technique: [[explore-skipped-at-fixed-rate]] Every candidate a filter discards or stops early is fully evaluated anyway with a fixed probability (default 0.3), and those outcomes are marked as explored so they can feed the filter's lessons.
- technique: [[shadow-challenger-on-disagreements]] Run a challenger policy in shadow beside the incumbent; count only candidates where the two disagree, and execute the union of both sides' requested evaluations so neither side's outcomes are censored.

### finetune-on-agent-trajectories
Statement: Fine-tuning a smaller model on agent trajectories, even a few hundred, from stronger models can raise its solve rate by many points. Gains are reported per scaffold and may differ on others.
Kind: pattern; parent: None; also hubs: []
Relations: supports mix-agent-training-data; contrasts improve-scaffold-before-weights
Evidence: 6 findings for, 1 against, 4 techniques; Implementations lines: 5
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
Evidence: 2 findings for, 0 against, 2 techniques; Implementations lines: 1
- for: [[one-clean-review-round-not-converged]] Across a 12-round unprimed review loop, confirmed correctness findings ran 15,10,1,0,3,0,5,2,4,1,0: round 4 found none and round 5 found a security bug. Rounds steered at the last fixes missed a showstopper one unprimed round found.
- for: [[switching-optimizer-past-plateau]] On 10 Frontier-CS problems no optimizer dominated (per-problem wins 3, 3 and 4); a different optimizer seeded from a plateaued candidate usually kept improving, and composing engines beat each alone at a matched $20 budget (63.2 against 55.4).
- technique: [[adaptive-optimizer-switching]] Switch optimizers adaptively: give the active engine a bounded evaluation slice, switch to the next after a set number of non-improving slices, share one hard evaluation budget, and always feed the running best forward.
- technique: [[no-evidence-is-not-converged]] Latch a refinement direction converged only when an iteration measures spec faults under 5% with its metric above 10%. A direction the iteration skipped is never counted converged, and mostly-error failures stop the whole task.

### improve-scaffold-before-weights
Statement: When an agent improves itself from its own runs, scaffold edits (prompts, memory, tools, control logic) are fast and reversible and keep credit traceable; weight edits hide which change earned a gain.
Kind: principle; parent: None; also hubs: ['unattributed-results']
Relations: supports ablation-ladder
Evidence: 1 findings for, 1 against, 0 techniques; Implementations lines: 5
- against: [[scaffold-self-improvement-varies-by-task]] A loop that edits only an agent's scaffold can gain on multi-step coding tasks yet give little on reasoning benchmarks, where the whole system may score below its base model used alone.
- for: [[self-improving-agent-below-base-on-reasoning]] On AIME and GPQA the self-improvement loop gave little, and the whole system scored below its base reasoning model used alone.

### label-each-text-with-its-role
Statement: When a model optimizes or reads several pieces of text, give each one a short description of its role, so the optimizer or agent knows what that text is for.
Kind: pattern; parent: None; also hubs: []
Relations: 
Evidence: 0 findings for, 0 against, 2 techniques; Implementations lines: 1
- technique: [[optimizer-maps-agent-before-edit]] Each round, generate a list of the parent's enabled plugins and their hooks, have the optimizer add what each plugin solves, its real capability, known failures and overlaps, and refuse evaluation without a written proposal.
- technique: [[separate-fields-for-injected-guidance]] Assemble each artifact's instructions just in time from project context, artifact rules and the template, kept as separate labelled fields rather than prepended into one text.

### mix-agent-training-data
Statement: When fine-tuning a model for agent work, mix trajectories from many datasets rather than only the in-domain one. One shared trajectory format makes mixing cost one converter per dataset plus one per harness.
Kind: pattern; parent: None; also hubs: []
Relations: supports holdout-matches-the-claim
Evidence: 2 findings for, 2 against, 6 techniques; Implementations lines: 4
- against: [[combined-env-datasets-mostly-gained]] Fine-tuning on two SWE environment datasets combined, against the better one alone on SWE-bench Verified, scored 68.0% vs 66.0%, 60.3% vs 59.8% and 65.5% vs 65.0%, and fell 61.4% vs 62.4%; runs not stated.
- against: [[trajectory-format-churned]] A trajectory-format project replaced its own schema with another within about eight months; that successor's versions already differ across repositories (v1.7 against v1.8), and its validator rejects every version but its own, so pinned converters need upkeep.
- for: [[combined-env-datasets-mostly-gained]] Fine-tuning on two SWE environment datasets combined, against the better one alone on SWE-bench Verified, scored 68.0% vs 66.0%, 60.3% vs 59.8% and 65.5% vs 65.0%, and fell 61.4% vs 62.4%; runs not stated.
- for: [[mixed-agent-data-beat-in-domain]] Fine-tuning an 8B model on mixed agent datasets scored 16.6% on SWE-bench against 11.0% when trained on one in-domain dataset.
- technique: [[blank-old-axtrees-to-fit-training-limit]] To fit a web trajectory under a 70000-character training limit, blank the accessibility trees in earlier observations, trim the last observation by the remaining overflow, and add an inline trim notice.
- technique: [[condenser-sft-by-replaying-trigger]] Replay each training trajectory through the agent's own summarizing-condenser trigger logic. A trajectory with n condensations yields n + 1 trajectory records, matching the condensed history the agent would see, plus n condenser records holding prompt and generated summary.
- technique: [[escape-call-markup-outside-call-role]] In fine-tuning data, HTML-escape function-call markup that appears in any message other than a function-call message, so the model is never taught to emit calls in the wrong role.

### optimize-related-tasks-together
Statement: When optimizing a prompt or program for many related tasks, one search over all of them can carry what it learns on one task to the others, and need not lose to a dedicated run per task.
Kind: principle; parent: None; also hubs: []
Relations: overlaps search-from-an-archive
Evidence: 1 findings for, 0 against, 0 techniques; Implementations lines: 1
- for: [[multi-task-search-beat-single-task-reruns]] On KernelBench, a multi-task search converged faster and solved more problems at every speedup threshold than dedicated single-task reruns, but only the 10 problems where multi-task did best were rerun.

### optimizer-prompts-omit-measurement
Statement: When a model edits a harness or prompt under search, the prompts that steer it describe the work to be done, never how it is measured: no benchmark, evaluation, grader, rubric or score words.
Kind: pattern; parent: None; also hubs: ['misleading-scores']
Relations: borrows_from gather-facts-blind-to-the-goal; overlaps regularize-search-moves
Evidence: 1 findings for, 0 against, 1 techniques; Implementations lines: 2
- for: [[rubric-scores-rose-when-optimizer-saw-rubric]] Across 197 paired tools, rewriting raised the median model-judged rubric score of every description part from 1.0-2.0 to 4.7-5.0; the rewriting prompt named the same parts the judges scored, so the gain partly measures compliance.
- technique: [[generic-grader-feedback-to-optimizer]] Feed the optimizer only a plain description of what a rule check wanted, and a fixed generic failure message for other judges; keep raw grader rationales in audit logs, so reflection cannot write a rule that imitates the check.

### pick-proposer-model-by-gain
Statement: When a search can call several proposer models, pick the model for each proposal by a bandit rewarded only by the improvements its past proposals made, optionally blended with cost, rather than one fixed model or a uniform mix.
Kind: pattern; parent: None; also hubs: ['wasted-model-calls']
Relations: supports search-from-an-archive; contrasts alternate-comparable-models-per-step
Evidence: 1 findings for, 0 against, 2 techniques; Implementations lines: 1
- for: [[weighted-parents-and-bandit-beat-greedy]] In one evolutionary code search, weighted parent sampling beat hill-climbing, which plateaued early, and beat random search; a bandit choosing the proposer model beat one model and a uniform ensemble.
- technique: [[asymmetric-bandit-over-mutators]] Treat each proposer model as a bandit arm rewarded by the child's score minus the larger of baseline and parent scores, floored at zero, so only improvements count. Choose by UCB1 with epsilon exploration; failed evaluations get the worst reward.
- technique: [[cost-blended-model-bandit]] Blend each proposer model's bandit score with a normalized cheapness score by one coefficient, 0 for reward only and 1 for cost only, and keep epsilon mass on the models that did not win.

### refine-callees-before-callers
Statement: When a loop refines parts that depend on each other, fixing one can break its callers, and the loop oscillates. Change one part at a time, only once the parts it calls pass their tests or are given up.
Kind: pattern; parent: None; also hubs: []
Relations: overlaps localize-the-edit-site; borrows_from propagate-invalidation
Evidence: 2 findings for, 1 against, 1 techniques; Implementations lines: 2
- against: [[own-earlier-code-order-hurt]] Filling stubbed files in random order passed 22%, against 17% in dependency order; the authors attribute the drop to the agent conditioning on its own wrong earlier code.
- for: [[specforge-solve-and-transfer]] A spec search solved 88.9 to 94.9% of DevEval+ entities, 5.7 points over the closest prior method, with callee-first ordering its largest ablated contributor; its specs beat a product spec on easy new-feature tasks, 74.5 vs 55.7.
- for: [[topological-order-raised-coding-agents]] Giving Cursor and Claude Code a callee-first topological build order gained 6 to 10 points of entity solve rate on DevEval+.
- technique: [[gap-weighted-bandit-picks-entity]] Among parts that fail and whose callees are solved or exhausted, choose the next one to refine with a discounted UCB bandit, scoring each arm's mean plus exploration times that part's pass-rate gap.

### select-changes-with-the-deployed-agent
Statement: A change's value, such as a repair or prompt edit, belongs to the agent that will run it: model, prompt, history handling and decoding. Confirm changes by that agent's own runs, not a stronger model, replay or judge.
Kind: principle; parent: None; also hubs: ['unchecked-verdicts']
Relations: overlaps record-harness-version; supports grade-by-world-evidence
Evidence: 52 findings for, 5 against, 20 techniques; Implementations lines: 18
- against: [[accept-every-edit-beat-gate-strong-model]] In a 499-run descriptive sweep, accepting every skill edit beat the fully gated baseline for the strongest target in 3 of 3 and 3 of 4 comparisons, but won only 1 of 4 for a weak target.
- against: [[cheap-rollouts-strong-reflector-transfer]] Optimizing a prompt with cheapest-model rollouts and a strong reflector, then deploying on a stronger model, scored 59.4% against 50.4% without this recipe on HotpotQA at about 14x less cost; pooled gain over 48 setups: +2.8%.
- against: [[regularized-search-gains-on-flash]] With Gemini 3.5 Flash frozen, the coding search went from 64.6 to 78.7 on Terminal-Bench 2.1 and 76.8 to 79.0 on SWE-bench Verified, larger gains than with Claude Opus 4.8 (74.2 to 80.2, 82.0 to 83.8).
- against: [[self-made-memory-transferred-across-families]] On AppWorld, all nine generator-by-agent pairs across three model families gained from the generated memory; GPT-5.4-mini gained +16.8 from another family's memory against +15.9 from its own.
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
Evidence: 0 findings for, 0 against, 0 techniques; Implementations lines: 2

### state-task-rules-in-the-seed
Statement: A prompt optimizer rarely invents a task rule that the seed prompt does not state. Write such rules into the seed rather than relying on search to find them.
Kind: principle; parent: None; also hubs: []
Relations: 
Evidence: 1 findings for, 0 against, 0 techniques; Implementations lines: 1
- for: [[instructions-carry-conditional-rules]] Optimized instructions mattered most on a task with conditional rules that a few examples cannot show (HotPotQA Conditional); elsewhere demos carried more of the gain.

### steer-stalls-with-questions
Statement: A stalled agent can lack direction, a hypothesis about where the remaining gap is, rather than information. A short question carrying no answer, asked at a decision point such as a plateau or a claimed limit, can supply it.
Kind: principle; parent: None; also hubs: []
Relations: borrows_from enforce-advice-at-action-points; contrasts keep-loaded-context-small
Evidence: 4 findings for, 0 against, 2 techniques; Implementations lines: 4
- for: [[equipped-agent-inherited-false-limit]] A kernel-optimizing agent with 37% of its prompt as reference material, a lever menu and a memory file plateaued at 0.48-0.50x FA3 after 133 steps ($660); its memory recorded a false "DEFINITIVE" limit that fresh sessions inherited without the reasoning.
- for: [[question-closed-stalled-evolution]] An evolution lineage whose directives were questions climbed from 0.29 to 0.78 then stalled; one human question about whole-call profiling found host copies and closed the rest.
- for: [[question-steered-agent-passed-reference]] A question-steered kernel agent reached 1.13x FA3 on the same evaluator where the equipped one plateaued near 0.5x; every large gain followed a layer-moving or limit-rejecting question, none an information-supplying one.
- technique: [[answer-free-steering-questions]] Steering questions carry no answer, demand a measurement with stock tools, move the agent to another layer or challenge a claimed limit; ask at start, plateau, claimed limit or completion, a suspicious win, or an explained-away correctness break.
- technique: [[plateau-streak-pivot-prompt]] Count evaluations since the last score that beat an anchor by epsilon, with grader errors counting; at a threshold, with a cooldown, send a pivot prompt asking whether ideas were ruled out by evidence or reluctance.

### write-tools-during-the-task
Statement: Instead of searching offline for a better harness, prompt the agent to write small task-specific tools while it works, reminding it after each tool result. Whether this helps depends on the model: weak models can loop on tool-making.
Kind: pattern; parent: None; also hubs: []
Relations: overlaps grow-the-harness-from-agent-asks; supports select-changes-with-the-deployed-agent
Evidence: 3 findings for, 1 against, 1 techniques; Implementations lines: 2
- against: [[self-tooling-hurt-weak-models]] On the same 50 problems, the tool-creation scaffold took GPT-5-Nano from 44% to 14% and GPT-5-Mini from 60% to 58%, while GPT-5 rose 60% to 68% and Claude 4.5 Sonnet 62% to 76%.
- for: [[in-task-tools-beat-offline-search]] On a 60-problem subset with one model, two prompt blocks scored 65.0% against offline scaffold searches at 56.7% and 53.3%; one offline search run is stated to cost about $22,000.
- for: [[in-task-tools-raised-verified]] On full SWE-bench Verified, one sample, the tool-creation prompts raised three models: 70.6% to 75.4%, 74.2% to 77.4%, 65.0% to 68.4%. Cost per issue moved little ($0.56 to $0.68 for one model).
- for: [[per-step-tool-reminder-raised-solve]] On 50 SWE-bench Verified problems with one model, no tool creation solved 62.0%, a tool-creation prompt alone 64.0%, and the prompt plus a reminder after every step 76.0%; one run each, no interval.
- technique: [[nudge-skips-long-output]] Append a reflection nudge after every tool result asking whether a tool would help, but skip it when the output exceeds 10,000 characters; the truncation warning then suggests writing a viewer tool.
