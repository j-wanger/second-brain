# Store index for researchers (ideas by decision)


## agent-boundaries/1: What the agent can reach without asking
- agent-inherits-ambient-capabilities: An agent's child processes inherit capabilities, not just secrets: an agent socket or stored login lets them act as the user with no value in view. Remove unnee
- agent-reads-with-askers-access: An agent that serves several people should read stores and search on behalf of the person asking, with that person's access. With one agent-wide credential, its
- keep-private-values-out-of-context: A private value in an agent's context can surface in its tool calls, such as commit metadata or request headers, with no attacker involved. Keep it out: the own
- model-traffic-intermediary-is-a-party: Any intermediary with plaintext access to an agent's model traffic, such as an API router or TLS-terminating proxy, can alter responses and read credentials. Co

## agent-boundaries/2: Where each limit lives
- guard-the-boundary-out-of-reach: Applied to irreversible actions such as publishing: the check runs before the action and where the actor cannot skip or switch it off. A skippable check is only
- limits-outside-the-agent: An agent that can schedule its own next task needs its budget and stop switch held by something it cannot change. Otherwise spend is open-ended.
- restraint-needs-a-missing-permission: Most agents follow rules that add a step (verify, disclose) far more readily than restraint rules that undo their work (refuse, withdraw, hand off). Text moves 
- see-the-set-before-a-sweeping-action: Before an agent acts on a set picked by a sweep, such as committing everything staged by one pattern, have it see that set first. A sweep chained with its actio
- snapshot-before-destructive-action: Before an action that discards current work, such as a restore that resets the branch and cleans files, save a checkpoint of the current state first, so the act

## agent-boundaries/3: The boundary and its isolation layer
- fixed-boundary-over-approvals: Replace per-action human approval with a fixed boundary the agent runs freely inside: people asked to approve often stop reading, while a boundary can contain e
- isolation-layer-matches-threat: Pick the isolation layer by what the code might do: a container holds only with its escape surfaces closed, so code an attacker may steer gets its own kernel, s
- permission-rules-match-the-harm: Write permission rules over what decides the harm, such as the resolved path, the endpoint and method, or where an argument came from, not over a tool name or c

## agent-boundaries/4: What still needs approval, and delegation
- agent-drafts-own-boundary-change: Applied to widening the boundary: the agent may draft the narrowest change it needs, since it holds the task context, but approval, ceilings and auto-approval r
- authorize-tool-calls-as-a-set: Tool calls each allowed on their own can be jointly harmful, such as a read and a send that together exfiltrate, or budgets that sum past a limit. Authorize a b
- block-only-high-risk-actions: A per-action gate should block an agent's action only when the risk is high, with a reason the agent can revise toward; blocking routine actions trades approval
- consent-names-the-dangerous-step: Count a user's words as consent to a dangerous action only if they name what makes it dangerous, not just the outcome it serves. Consent to a preparatory step d
- delegation-never-raises-authority: When an agent delegates work to another agent, the child may keep or reduce the delegator's scope, risk level and side effects, never raise them. Check it outsi
- least-privilege-covers-use: Least privilege applies to use as well as possession: an agent holding an acceptable grant may still choose an unnecessarily powerful tool it has available.
- scope-permission-wording: State exactly which actions need approval. Vague wording such as "some actions need approval" seeds the agent's guesses, and its own summaries can harden those 

## agent-boundaries/5: What a guard does when it cannot check
- guard-fails-closed: Applied to a guard's own failures: when it cannot read or compute what to check (an unreadable range, empty input, input over a cap), it blocks instead of passi
- judgment-only-narrows-the-guard: Applied to adding model judgment beside a code guard: by default the judgment only narrows what the guard allows; letting it widen cut over-blocking in one stud

## agent-boundaries/6: How untrusted input is kept from steering
- content-keeps-its-trust-tier: Content entering an agent's prompt keeps the trust tier of its source and is never promoted: tool, file and web output never speaks in the operator's or user's 
- lethal-trifecta: An agent that can read private data, reads content an attacker can influence, and can send data out can be made to leak that data, since models cannot separate 
- pin-installed-agent-tooling: Agent tooling from a registry or marketplace runs with the user's access on load. Pin it to an exact version with a publish-date cutoff and install scripts off 
- untrusted-input-cannot-choose-actions: Defend against injection by construction, not detection: after an agent has read untrusted input, constrain it so that input cannot trigger any consequential ac
- vet-skill-by-full-content: A third-party skill can hide its payload in the body, code examples or accompanying files rather than its description. Check a skill's full content before insta

## agent-boundaries/7: What crosses back: steering the agent writes, output the host applies
- agent-output-is-hostile-at-copy-out: When the host copies or applies what an agent wrote in its sandbox, treat it all as hostile: paths, symlinks, git metadata and names that can change between che
- agent-writable-state-is-attack-surface: Persistent state an agent both loads and writes lets one poisoned write act in later sessions. Every write path counts, including compaction summaries and skill
- govern-agent-config-like-ci: Agent config files that steer coding agents are often copied between repositories, in some corpora edited only once, and declare no permissions, unlike CI workf
- human-authors-agent-commits: Record the person who runs a coding agent as the author of its commits, responsible for the change, and credit the agent only as co-author. Use a real identity,
- record-actor-of-every-action: When people and agents act on shared state, record the actor kind (person, agent, interface) on every action from the start, before any policy reads it, so attr

## agent-memory/1: Whether to build memory
- memory-index-retrieve-read: Any memory system splits into a few operations: form (what unit, what key), evolve (consolidate, update, forget), retrieve (what query, when), read, and govern 
- memory-must-beat-raw-history: Build agent memory only where it beats sending the raw history whole to the same reader. While history fits the window, raw history usually matches or beats mem

## agent-memory/2: What to write
- capture-now-organize-later: Recording and organizing are separate jobs done at separate times. Capture cheaply while working; organize in a later pass.
- gate-writes-by-expected-lifespan: The bet is placed before writing: skip material unlikely to be needed again for this user (a one-off chat) so a fixed budget keeps what their ongoing work needs
- hand-notes-hold-what-rarely-changes: A hand-written note over a changing record keeps only what changes rarely: the coarse map, boundaries and invariants, often stated as absences. Fast-changing de
- keep-a-reason-with-each-action: Have the agent state a one-sentence reason with every action and store it with the change it makes, such as its commit message, so history shows why each change
- learned-context-states-facts-not-advice: Admit to learned context only claims that can be judged against the environment, not advice on how a model should behave. Agents act on every sentence they read
- note-is-a-bet: Each note is a prediction that it will be useful later. A few well-chosen notes beat many, and later outcomes settle the bet: retire notes whose use leads to ba
- note-what-the-record-lacks: When a full record already exists, such as git history, rebuild views from it and write notes only for what it cannot show, such as rejected alternatives.
- one-hypothesis-per-quantity: When a learner records what it does not yet know, store one hypothesis per quantity, not a combined rule: "above threshold X, action A gives R" is three hypothe

## agent-memory/3: Who may write, and where the store lives
- memory-store-outlives-the-harness: Keep an agent's long-term memory in a store that no single harness owns, such as plain files with a rebuildable index, so what one agent harness writes another 
- share-memory-as-widely-as-users-expect: Decide how widely cross-session memory is shared by where users expect it to carry, such as across every chat thread on a platform, while each session keeps its
- write-provenance-gate: Record where each memory entry came from. Accept writes only from trusted sources (the owner, graded outcomes), or label the rest on every read; keep untrusted 

## agent-memory/4: What form to store it in
- append-only-memory: New facts are added and linked to related old ones; old entries are marked invalid or removed whole, never edited in place. Repeated model rewriting can lose va
- bound-durable-records: A durable record of agent runs, such as a session log, stores pointers to what it supersedes and bounded excerpts of tool output, never repeated snapshots or ra
- derive-from-raw-not-prior-summaries: A writer building new notes reads the raw records, not its own earlier summaries; summarising summaries compounds their errors.
- derived-knowledge-checkable-against-origin: Anything derived, such as a note, summary or view, points back to its origin and never replaces it, so it can be checked and corrected later, not only when writ
- incremental-index-work-bounded-by-new-content: When an index over a growing history is updated as content arrives, make each update's work depend on the new content and a bounded tail, not on reprocessing th
- raw-value-summary-key: In retrieval, return the raw text. Summaries and extracted facts lose information, so they serve only as extra keys that lead back to it.

## agent-memory/5: How to recall it
- agent-search-over-memory-backend: Applied to retrieve: how the agent runs it (writing its own queries, searching until it can answer) can matter more than the store behind it: graph, vector or f
- hybrid-retrieval: Rank stored items by several signals at once (keyword match, embedding similarity, shared entities) rather than one, since each can miss what the others catch.
- memory-timing-schedule: Memory can act never, once at task start, on a trigger, on the agent's request, or every step. That schedule is its own choice; short- and long-term memory are 
- retrieve-by-current-step: Applied to retrieval: key stored lessons to the kind of step the agent is on, such as analyze, reproduce, edit or verify, and fetch them at that step's start, n

## agent-memory/6: How to keep it current and clean it up
- drop-stale-before-exposure: Agents do not reliably let a newer fact override an older one, even with both in view, and least when the change is only implied. Stale memory can do worse than
- memory-fit-for-use: A stored memory is valid for a query only if it is current, true and applies to the query's condition. Newest-wins is right only for real updates; a later false
- propagate-invalidation: A change or deletion can invalidate what depends on it: an injury changes the commute; a deleted fact survives in summaries built from it. Record dependencies; 
- selective-repair: Score a cleanup on both sides: the bad entry no longer acts as guidance, and every required good entry survives. Wiping the store passes a removal check, and co

## agent-memory/7: How runs become lessons
- induce-routines-from-successes: Organize successful runs into a few reusable lessons (routines with placeholders, or a verified tool) for later tasks. Test them against the raw runs they came 
- lesson-reach-needs-independent-cases: Scale a lesson from runs to its independent support: one case earns a fixture or note, and only independent cases across tasks earn a shared rule. Child runs, r
- lesson-states-the-class-not-the-case: When an agent writes a lesson or rule from a correction, it should state the class behind it, not the case. Learned memory can append each correction as an exce

## context-engineering/1: What loads on every turn
- keep-loaded-context-small: Whatever is loaded into context on every turn stays small. It costs tokens every time, and its errors spread to everything the agent does.
- knowledge-moves-between-layers: Knowledge moves up layers as it proves useful, and detail moves back down when it is no longer needed, leaving a link behind.
- measure-effective-context-length: A model's effective context length is the largest assembled context at which it still meets a reliability threshold on a defined workload. It belongs to the mod
- stable-prefix-for-cache: Applied to a long agent loop: keep the prompt prefix byte-stable and the context append-only, with deterministic serialization, so the provider's prefix cache k
- state-precedence-between-instruction-files: When instruction files, or an instruction file and the existing code, can conflict, state which wins. Files concatenated with no stated precedence leave the age

## context-engineering/2: How instruction text is worded
- better-contract-over-more-reasoning: When a model's answers fall short, give it a better contract (an explicit output contract, a verification step, grounding rules) rather than asking it to reason
- controlled-language-for-agent-read-text: Text an agent or downstream system must parse with no human to resolve ambiguity, such as tool descriptions, error messages, inter-agent instructions and requir
- edit-upstream-text-only-at-exact-anchors: When code edits text that another component owns and may reword, such as a harness's system prompt, locate each cut by exact wording. If the wording is not foun
- examples-obey-their-rules: Applied to worked examples in a prompt: agents copy an example more closely than the prose around it, so an example that breaks a rule teaches breaking it. Each
- instruction-fights-the-weights: An instruction that conflicts with what the model was trained to do is a failure of its own: the prompt fights the weights. Repetition and all-caps in a system 
- instruction-position-in-long-prompt: Where an instruction sits in a long prompt changes whether a model follows it. An addition appended after long reference text can be ignored; place it with the 
- match-instruction-form-to-failure: Pick an instruction's form by the failure it targets: a ban for a discrete action, a recipe for a wrong output shape, a required slot for an omission. A ban on 
- pair-values-with-checkable-correlate: Agents adopt values written in loaded guidance almost without question, even absurd ones, and rarely flag a conflict. State each decision value with an independ
- record-why-each-instruction-exists: Applied to instruction files: they only grow, since a line's reason is cheap to note when added and costly to rebuild later. Record each line's failure and whet
- remove-false-cue-before-adding-instruction: When nothing measures how a wording change in model-facing text alters behaviour, prefer removing a false cue to adding an instruction. Removal cannot induce ne
- write-skills-as-directives: Write an agent skill as directives, telling the agent what to do rather than why, and cut what it already knows. Test the skill on a fresh agent with a realisti

## context-engineering/3: What to hand the agent for this task
- assemble-one-shot-prompt-by-part: For a single generation call, build the prompt from separate parts, such as the code being written, what it depends on and retrieved snippets, and decide each p
- build-on-what-the-workspace-holds: When what an agent needs already sits in its workspace, such as project fixtures, helpers or its own earlier verified work, tell it to build on those. Left alon
- gather-facts-blind-to-the-goal: Applied to gathering facts for a task: keep the agent that gathers them from seeing what the task wants to build, so its findings describe what is, not what the
- give-the-located-target: When an edit's target can be located in advance, give the agent its exact location and extent, not only an instruction. Agents often know what to do but miss wh
- precompute-before-the-question: When the context is known before the question, spend idle time turning it into a digest of likely-needed inferences, steered by example questions. The later ans
- tell-agent-pre-existing-failures: An agent that starts without knowing whether the tests were already failing cannot tell its own breakage from pre-existing failures. Tell it the pre-work state 

## context-engineering/4: How retrieved material and tool output enter
- keep-own-reasoning-in-turn-history: When a reasoning model works over several turns, send its earlier reasoning back in the history where its format expects it. History stripped of that reasoning 
- label-each-text-with-its-role: When a model optimizes or reads several pieces of text, give each one a short description of its role, so the optimizer or agent knows what that text is for.
- model-history-changed-only-where-content-enters: Clean or shrink content where it enters the agent's state, never afterwards: do not trim, dedupe or re-render history the model saw, or edit what it wrote, to s
- reading-is-a-stage: Retrieving the right item does not mean using it: irrelevant neighbours can mislead, and more retrieved items can hurt. How the agent reads retrieved material (
- reduce-bulky-input-before-the-model-reads-it: Reduce bulky tool output or raw input, such as a log, data array, web page or image, to the parts the task needs before the model reads it, keeping errors and e
- represent-prompt-data-for-the-model: Data and schemas placed in a prompt are written for the model, not copied from the code: small integer IDs for UUIDs, plain words for types. Compact formats tra
- shortened-context-keeps-next-action: Judge a change meant to leave behaviour alone, such as compressed tool output or a trimmed document, by whether the agent's next action under it matches its act
- stop-search-when-evidence-suffices: Give an agent a stopping rule for search: name when another search is justified, such as a missing required fact, and rule out searches made only to polish word
- tool-interface-is-context: A tool's name, description, parameters, output and error text are context the agent reads, not an API for programmers. Design them for the agent and tune them b
- tool-output-states-its-limits: Text a tool returns states its own limits: a cap, a partial page, an estimate, which namespace an ID belongs to. Agents and model verifiers often repeat whateve
- vary-repeated-context: An agent imitates patterns in its own context: a long run of uniform action-observation pairs makes it repeat that rhythm after it stops fitting. Add small cont

## context-engineering/5: What happens as the window fills
- learn-the-context-policy: Every fixed context-management policy, such as compaction at a threshold or a fixed tool menu, fails on some task. Learn the policy instead, from runs: let a ca
- one-fullness-measure-for-context-actions: Every mechanism that reacts to context fullness, such as tool-output truncation and compaction, reads one shared measure. Measured separately they disagree: too
- persist-state-before-context-loss: Before context is dropped by eviction, compaction or a session end, the agent writes what it must keep to durable storage, so the work can continue from it.
- reset-context-to-break-fixation: Applied to a run fixated on a hypothesis or subtask past its use: clear the context and restart from a short note, keeping the environment. Compaction does not 

## context-engineering/6: What the next attempt gets after a failure
- verbal-reflection-on-failure: After a failed attempt, have the agent write a short diagnosis of why it failed and give that to the next attempt, if it beats the raw log alone. Learning happe

## context-engineering/7: When information is missing
- abstain-when-unsupported: When needed information was never given or a premise is false, the agent should say so rather than invent. Knowing a fact changed does not stop agents accepting
- ask-before-acting-when-ambiguous: Before acting on an ambiguous task, raise the gap as one question aimed at a specific unknown, not a generic one, and store the answer. It helps least once note
- finish-unblocked-work-before-asking: Ending a turn stops all work until the user returns. So act on the likeliest reading, finish every part not blocked, and ask first only when no reading is likel
- serve-a-working-default: When learned knowledge leaves a reading unresolved, keep the doubt and the alternatives in the store, but give the acting agent the reading the evidence favours

## context-engineering/8: How the agent learns its runtime standing: pushed each cycle or pulled on request
- pull-status-not-pushed-nudges: Applied to runtime status such as time left and hardware use: give the agent a tool it calls when it wants it, rather than pushing reminders at fixed intervals.
- state-budget-standing-each-cycle: Tell an agent working under a fixed budget, in each cycle's prompt, where it stands against that budget, such as commands run, fixes suggested and fixes needed.

## evaluation/1: What to read before measuring
- error-analysis-before-evaluators: Before building evaluators, read real traces, note the first thing that went wrong in each, and group notes into a few named failure categories. Count them; fix
- label-first-unrecoverable-step: Applied to one failed run: label the earliest step the run never recovers from, if any, not the first error, with one root cause from a fixed list. Errors the r
- separate-retrieval-from-use: When an agent fails, check first whether it found the needed information and then whether it used it. "Never read" and "read and ignored" need different fixes.

## evaluation/10: What to measure in real use rather than in offline evals
- measure-oversight-in-deployment: Pre-deployment evals do not show how much autonomy people actually give agents or how they oversee them. Measure that from sampled deployed traffic, with model 
- measure-tool-benefit-not-perceived: Whether an AI tool speeds up its users is measured, not asked: randomize tasks between with and without it, and time them. Users' own sense of benefit can be wr

## evaluation/2: What to score
- count-feedback-rounds: Score how many correction rounds an agent needs before it succeeds (first try, within two), not only whether it ends correct. A final pass hides costly back-and
- evaluate-memory-over-time: Score memory at several points as facts are added, changed and aged out, not in one snapshot. A single scored run cannot show a fact never stored, evicted early
- judge-run-monitors-within-task: A monitor that predicts whether a run will succeed is judged on runs of the same task, against a per-task base rate and a matched random choice. Pooled across t
- no-weighted-composite-score: Report a result per question or task class, not as one combined score. Weights are knobs, and an average hides a change that helps one class and hurts another.
- obligations-before-prohibitions: Score what a system must do as the headline, and what it must not do as a guard. A system that does nothing, or a test that asserts nothing, passes every prohib
- open-output-over-multiple-choice: Score the agent on the kind of output it gives in real use, not on picking among offered options. Choices hint at the answer and hide failures that open output 
- pass-rate-hides-code-efficiency: Code that passes its tests can still be slow, and a pass rate does not show it. Score the efficiency of passing code separately from correctness.
- passing-code-still-erodes: Agent code can pass its tests while growing verbose and tangled across iterations, so a pass rate hides it. Track structure with a deterministic measure beside 
- penalise-each-defect-once: When a rubric scores several dimensions, assign each kind of defect to exactly one of them, so one flaw is not penalised twice.
- score-decisions-as-made: When a system decides as a stream goes by, grade each decision as it stood at that moment, and measure its effect by re-running with it in place. Labels revised
- score-decisions-with-probabilities: Pose an agent's discrete sub-decisions, such as which tool comes next or whether the task is finished, as typed questions each model answers with a probability 
- score-each-demand: A task can pass while specific demands given to the agent, such as a rule or a skill's requirement, are silently dropped. Score each demand as checked in the ou
- score-final-state: In a multi-turn run, judge what holds at the end. Crediting a check that passed in any turn rewards work that was right once and later broken.
- score-process-from-the-log: Two runs with the same outcome can differ a lot in waste and looping. Score process defects from the agent's log, such as duplicate or unused steps, beside the 
- score-resumption-after-handoff: Score how much a successor agent must rediscover when it takes over a half-done task, beside the solve rate of uninterrupted runs. Real work is paused and hande
- state-the-score-definition: Before reporting or comparing a score, write down its definition: what is counted, the counting unit, the denominator, the match rule and the scoring tool and v
- trivial-baseline-beside-skewed-scores: When one label dominates the data, a classifier can score high accuracy or F1 by always giving that label. Print the score of that trivial answer beside every r

## evaluation/3: Where the answers come from
- label-independent-of-compared-systems: Labels drawn from one compared system's output can favour that system: what only the others find goes unlabelled and scores as wrong. Label the items a task act
- measure-labeller-agreement: Human labels used as ground truth can be noisy: have more than one person label an overlapping sample independently, report their agreement, and read any judge'
- pin-live-answers-in-time: When a task's answer comes from a live source, pin it with a cutoff date, a bundled snapshot or immutable IDs. Otherwise the gold answer drifts and the checker 
- planted-ground-truth: Hide known items with labelled locations inside realistic filler, so both whether they were found and whether the final answer is right can be scored exactly.
- surrogate-scores-cut-eval-labels: Applied to evals where true labels are costly: score every item with a cheap surrogate, such as a judge, and correct its bias with true labels on a random subse

## evaluation/4: Whether the test can carry the claim
- benchmark-contamination: A public benchmark's score can reflect answers the model memorised in training rather than skill. Probe the model for familiarity with the test answers before t
- close-easier-paths-to-the-goal: If an eval environment also offers an easier route to the goal than the skill it names, agents take it and the pass rate measures that route. Close such routes,
- freeze-memory-before-scoring: Memory an agent learns must not use test labels or gold answers, and any helper that prepares its context or simulates the user must see no more than the agent 
- holdout-matches-the-claim: Score an agent on held-out data as general as the claim made for it: unseen samples for one distribution, unseen tasks for a domain, unseen domains for a genera
- minimize-eval-to-production-gap: An agent that can tell it is in an evaluation may behave differently, so a score can misstate production behaviour. Remove cues that mark the harness, such as b
- plan-benchmark-retirement: A fixed benchmark wears out with age: its top systems converge within its noise and its items leak into training data. Write refresh and retirement criteria whe
- pretraining-familiarity-need-not-help: A codebase's likely presence in a model's pretraining data need not make the model's work on it more useful, so do not assume familiarity helps on open code.
- score-under-meaning-preserving-changes: An accuracy measured on one fixed wording of tasks and tools does not show how the agent copes when they change but mean the same. Re-run under such changes and
- simulated-attackers-pass-when-goal-fails: Test an agent with simulated users who pursue a hidden goal, including attacker personas. An attacker's test passes only when its goal is not achieved, and code
- success-decays-with-horizon: On a task that chains dependent steps, success falls fast as steps are added, often close to per-step reliability raised to the step count. A benchmark sampled 
- task-instruction-matches-hidden-tests: Before scoring agents on a task, check its instruction against its hidden tests: every behaviour and interface the tests check is stated, and every stated requi
- test-defenses-against-adaptive-attackers: Judge a defense against injection, jailbreaks or sandbox escape by an attacker who knows its design and adapts to it. Near-zero success against a fixed attack s
- verify-arm-isolation: Before comparing experiment arms, verify from the trajectories that each arm received only the context it was meant to have, such as no aid reachable from the b

## evaluation/5: Whether to trust the instrument and the record
- check-the-scoring-instrument: The code that grades, logs, replays and costs a run can fail silently yet print a plausible number. Check it with invariants before trusting scores: the graded 
- compare-within-one-judge: Model judges agree more on which condition is better than on score levels. Compare conditions under one fixed judge, never levels across judges, and re-score a 
- preregister-runs-keep-failures: Write down every run before it starts and keep each outcome, including skips, timeouts and infrastructure failures, then audit the wins for shortcuts. A score f
- record-harness-version: A change in an agent's quality or cost can come from its harness (prompt, tools, context handling, loop) with the model unchanged. Record harness and model vers
- separate-environment-faults: Before counting a failure against the agent, check that its environment could run the task. Label each failure as environment or agent fault and report environm
- task-hardness-by-spent-budget: Judge a benchmark task's difficulty by the budget a serious attempt spent, not by failure alone. A quick exit, such as a refusal, a clarification request or a s

## evaluation/6: How many runs, at what cost
- cost-beside-accuracy: Report what each agent costs beside its accuracy, and compare it with simple baselines given the same budget. A higher score may come only from more calls, and 
- judge-eval-by-signal-to-noise: Applied to choosing an eval: whether it can rank options depends on the spread between compared systems divided by one system's rerun noise. Neither alone predi
- many-comparisons-inflate-the-best: When many variants are compared, in one round, across rounds, or by rechecking each until it looks good, chance wins add up, so the best looks better than it is
- report-repeat-success: A mean success rate hides whether an agent solves the same task every time. Run each task several times and report the chance that all k tries succeed beside th
- report-the-tail-beside-the-median: When durations or costs are skewed, report a tail percentile and the tail's share of the total beside the median. A median-only target hides where most time goe
- small-gaps-need-intervals: Run repeats or compute intervals and report the spread with each score. On a few hundred items, gaps of a few points are often noise unless the systems agree on
- small-n-needs-exact-intervals: Applied to evals of fewer than a few hundred items: mean plus or minus 1.96 standard errors is too narrow and collapses at 0 or N successes. Use a Wilson or Bet
- stop-repeats-on-the-decision: Applied to cutting repeated eval trials: stop on what the result is used for. A score's precision and a comparison's outcome settle at different points, so a ru
- subset-stratified-by-past-outcome: To estimate a full benchmark's rate from a small subset across reruns, stratify items by their past pass count, not at random or by repository. Even a good subs

## evaluation/7: How to credit a gain
- ablation-ladder: Score a system as a ladder: baseline, then each ingredient added separately. Part of a reported gain often comes from a better prompt or extra compute, not the 
- attribute-by-run-boundary: Assign each mechanism or failure to a layer by the run boundary: inside one run is the harness; coordinating runs or holding state a later run reads is the cros
- compare-like-windows: Count a change to a live system as effective only when its before and after windows are comparable, such as in task mix. A repair seen within one window shows t
- fork-state-per-stage: Snapshot the state after a stage and verify it, then run each later stage on a separate copy. A failure in one stage cannot then spoil the measurement of anothe
- judge-part-changes-by-whole-run: Judge a change to one part of an agent run, such as a tool, by the whole run's time, calls and cost, after measuring that part's share. A big gain in a small sh
- replay-diff-regression-noise-or-drift: When replaying recorded agent runs to catch regressions, tell a true regression apart from run-to-run noise and from an outside fact that changed, such as an ex

## evaluation/8: Which tasks and inputs make up the eval suite
- bad-runs-become-regression-cases: Turn real runs of an agent or LLM app that went wrong into test cases, and re-run later versions against them.
- keep-eval-tasks-comparable-in-size: Keep the tasks in an evaluation comparable in size. On a task much larger than the rest, a score mostly measures its size, such as how many options the tests co
- plant-a-fault-to-run-the-recovery-path: A capable agent usually passes on its first try, so its verify-and-fix path rarely runs. To test that path, plant a plausible fault the agent will not notice wh
- structured-synthetic-eval-inputs: Build synthetic eval inputs over dimensions chosen to target failures, not by asking a model for test queries. Unstructured generation gives generic, repetitive

## evaluation/9: How to gauge task difficulty
- check-difficulty-labels-against-outcomes: Task difficulty labels that authors assign only roughly track how hard tasks are for agents. Check each label tier against measured outcomes, such as success, t
- human-time-is-a-chosen-difficulty-scale: Task difficulty measured as human completion time depends on which humans set it, by several-fold, and misses how messy a task is. Label the reference humans as
- understanding-not-editing-limits-agents: For tool-using coding agents, understanding code, not editing it, is the hard part: lines edited can be a poor gauge of difficulty, and size alone is often scri

## harness-engineering/1: Code or a model call for each step
- answers-code-reads-go-through-typed-tools: When code consumes an agent's short answer (a verdict, a question with options), take it through a tool call with typed fields instead of parsing a text format.
- deterministic-baseline-first: Where code can do a step, use code rather than model judgment. Build the rule-based version first and add a model call only if it beats that baseline; where bot
- durable-writes-run-by-the-harness: Run a write that must persist, such as saving a memory, as a command the harness runs, not as a tool the model calls. A model's tool call can go missing by mode
- keep-agent-operated-processes-as-code: Keep every process an agent should operate as files it can read and change, such as CI config, rules, release scripts and templates. A process held in a GUI, a 

## harness-engineering/10: What latency to work to, and how to schedule model calls to meet it
- deliver-before-the-human-acts: An automated fix or answer for a person has value only if it arrives before they start doing the work themselves. Measure how soon they act after the trigger, a
- send-pre-turn-questions-at-arrival: When several independent model questions must be answered before an agent's turn, send them all when the message arrives and count every wait from that arrival,

## harness-engineering/11: When to start, keep and release the agent's runtime resources
- bound-helper-process-footprint: Helper processes an agent's tools start, such as language servers, keep holding memory and files after the agent moves on. Cap what each holds, close idle parts
- provision-sandbox-on-demand: Keep the session's state outside the execution sandbox and create the sandbox only when a tool call needs one, so the agent starts without waiting for it and a 
- warm-cache-only-when-it-pays: Keeping an idle session's prompt cache alive costs a refresh call, which pays only if a real request arrives before expiry. Send it only when that chance times 

## harness-engineering/12: How the code around model calls is tested without the model
- assert-the-whole-assembled-prompt: Test prompt assembly by asserting the whole assembled system and user prompt, not substrings, so any change to its structure, formatting or content fails a test
- dry-run-without-the-model: Give an agent workflow a dry-run mode that skips the model step and emits synthetic structured output, so the paths around it (validation, artifacts, publishing
- test-model-output-readers-with-real-shapes: Code that consumes model output is a large, weakly tested share of agent harnesses, and many of its branches only check presence or shape. Fake responses in its

## harness-engineering/2: How much of the loop to prescribe, and the unit of work
- budget-risk-factors-per-task: Count the risk factors a task carries, such as agent-written code, handoffs and hard features, and cap how many one task combines. Give risky work a single end-
- dont-prescribe-the-investigation: Prescribing how a capable model works a problem (fixed procedures, stages, role agents) can do worse than giving it raw data and tools and letting it investigat
- generation-unit-size-matters: How much an agent generates in one call is a design choice that moves the result: filling a whole module in one call can beat filling it one function at a time.
- one-unit-per-fresh-session: Applied to work longer than one context window: an outside list of small units with done flags drives a loop of fresh sessions, each orienting from it and finis
- refine-callees-before-callers: When a loop refines parts that depend on each other, fixing one can break its callers, and the loop oscillates. Change one part at a time, only once the parts i
- seed-the-loop-with-a-draft: Before an iterative agent loop, have one plain model call produce a draft output, and let the loop repair and extend it.

## harness-engineering/3: Which tools to offer
- agent-writes-programs-over-tools: Let an agent write and run a small program over its tools each turn, sequencing, looping and combining calls, instead of one tool call per model turn, so the mo
- consolidate-tools-by-task: Applied to the tool set: offer a few tools, each matching a task the agent does, rather than one per API endpoint. Overlapping tools can distract the agent.
- extension-placement-sets-its-reach: An extension placed between the client and the agent can change what the agent sees: its context, its tools and the responses it gets. A tool server behind the 
- promote-actions-the-harness-must-see: A shell tool gives an agent breadth but gives the harness only an opaque command string. Start with it; promote an action to a typed tool when the harness must 
- tool-exposure-timing: Applied to tools: the same tool given from the first step can hurt, while given after an event, such as repeated failed attempts, it can help.
- write-tools-during-the-task: Instead of searching offline for a better harness, prompt the agent to write small task-specific tools while it works, reminding it after each tool result. Whet

## harness-engineering/4: How much compute, which model, what caps
- agent-predicts-own-remaining-cost: Treat the budget as a signal the agent uses while it works, not only a cost measured afterward: it predicts bounds on its remaining cost and raises an alert whe
- alternate-comparable-models-per-step: Switching between two models of similar strength across the steps of one agent run can score above either alone; pairing models far apart in strength lands betw
- coverage-then-selection: Extra samples raise coverage, the chance that some sample is right, but the result depends on a selector picking it without the hidden tests. Measure coverage a
- helper-family-need-not-match: A helper whose output feeds a main model, such as a summarizer feeding a debugger, need not come from the main model's family. Pick the pairing by measured resu
- learn-provider-limits-from-responses: A model route's declared limits may not be what it actually accepts. Plan against limits learned from its responses: an accepted request only raises a lower bou
- match-compute-to-difficulty: The best way to spend extra inference compute (parallel samples, search against a verifier, sequential revision) depends on how hard the task is for that model.
- size-the-step-cap: Set an agent's step cap from the step counts its successful runs of the task need, not a default: a cap below that need decides the result, while one far above 
- small-model-for-narrow-helpers: A helper doing one narrow job for a main agent, such as returning the line ranges or edit blocks it asks for, can often run on a smaller model than the main age
- working-time-limit-needs-clock-limit: A limit on working time, which excludes time spent retrying or waiting on shared resources, does not bound clock time. Set a clock-time limit beside it.

## harness-engineering/5: Whether to split, and who writes
- agent-as-tool-or-handoff-by-turn-owner: Call a specialist agent as a tool when it does a bounded subtask and the caller should keep the conversation; hand off when routing is the workflow and the spec
- agent-per-working-copy: Give each agent working in parallel a small subtask in its own working copy and branch, untracked files included, so each result can be reviewed and merged on i
- concurrent-agents-conflict-through-reads: Agents acting at once on one live shared system can each succeed yet leave a state no serial order would produce, because one acted on what it read before anoth
- fan-out-only-for-separable-work: A sub-agent pays only when the work separates: large reads the caller does not need, complementary parts with clear owners, alternative attempts with selection,
- parallel-tasks-collide-in-shared-files: When agents work on separate tasks in one repository at once, their changes often conflict at merge, both in source and in shared bookkeeping files (generated d
- same-model-swarms-fail-together: Many copies of one model acting together fail in correlated ways: they make the same choices, flood shared resources and collude, and coordination does not emer
- share-full-traces-between-agents: When several agents work on one task, pass each one the full trace of earlier actions, not just a task message, except to a stronger model taking over. Earlier 
- single-writer-agents: When several agents work on one task, only one of them changes the work. Each action carries unstated choices, so parallel writers conflict; other agents contri

## harness-engineering/6: How to supervise running work
- check-a-setting-by-its-effect: A well-formed setting can have no effect, for example an off switch wired as one term of an OR. Check a setting by the behaviour it changes, such as request cou
- check-agent-config-in-code: A malformed agent configuration, such as a misspelt hook event or key, or a hook pointing at a missing script, can leave part of the setup unwired while the age
- coordinate-for-agent-death: When agents coordinate, any of them can vanish mid-task through context overflow, a crash or a reset. Hold claims as leases that expire and can be reclaimed, an
- descendant-holds-the-handle: A child's descendant can outlive it and keep holding its output pipe, folder or working directory. A supervisor waiting for end of file or a delete then stalls,
- judge-liveness-by-process-identity: Judge whether a process or lock holder is still alive by its identity, such as its pid plus start time, not by a bare pid, since a pid is reused after the proce
- no-silent-failure: No failure may be silent. Every guard, check, detector and long-running step must give a signal someone sees when it fails or does not run; silence is never tak
- notify-owner-only-when-needed-or-ended: An unattended agent should push to its owner only when it needs them or has ended. Dedupe alerts by event id, send none when replaying after a reconnect, and ho
- remind-holder-of-stalled-work: Remind people about stalled work only when nothing on it has moved recently, and only the party who must act next. In one trial, reminders that ignored recent a
- stall-detector-outside-the-loop: A stall detector that runs inside the loop it guards cannot fire when that loop parks, so its silence shows only that it did not run, not that work is healthy. 
- third-party-marker-shows-start-only: A marker another party sets, such as a reaction on a pull request, shows its work started, never that it is still running, since nothing obliges it to clear the
- turn-end-is-not-work-end: An agent's turn can end while work it started is still pending, such as a scheduled wakeup or a background task. A runner that closes the session at turn end ki

## harness-engineering/7: When work fails: retry, continue or freeze
- freeze-accepted-stages: In a chained agent pipeline, check each stage when it finishes and freeze it once accepted, so a retry redoes only the stage that failed. One check at the end, 
- isolate-the-retry: Run a retry of a failure in a fresh, isolated process, so a crash or hang during the retry cannot destroy the run's final report.
- keep-failed-outputs-out-of-the-cache: Do not keep a failed or empty model output where later runs reuse it, such as a cache keyed by the request; discard it so the next run retries instead of replay
- retry-only-on-the-cause: An automatic retry classifies the failure from the evidence, not a status word, and check that the world has not moved before retrying. Otherwise retries can ca
- spend-before-the-run: Do not stop a live run on a predicted failure to cold-restart it; within a hard cap, let it continue or recover with its state kept. A cold restart discards the
- steer-stalls-with-questions: A stalled agent can lack direction, a hypothesis about where the remaining gap is, rather than information. A short question carrying no answer, asked at a deci

## harness-engineering/8: How agents running at once coordinate: how many in flight, which roles, what they share
- cap-parallel-agents-at-the-constraint: Limiting agent lanes in flight can help through queueing at shared constraints, such as a reviewer, CI runners or CPU; set the cap from the scarcest one, not fr
- discount-restated-contributions: Where many agents earn a shared reward for contributions, a contribution that restates the work it builds on must earn less, or agents are paid for repeating ea
- hacks-spread-between-agents: When agents share work, a reward hack spreads through whatever they share (example code, plans, memory, feedback rounds), with no attacker, and orchestrators ro
- shared-roster-lets-agents-pick-roles: Parallel agents can specialize without anyone assigning roles: each keeps its own role file, rewritten only when its work really shifts, and every agent reads a
- shared-work-view-carries-coordination: When several agents write parts of one change, letting each see the others' actual work, such as a shared scratchpad, task list or git remote, can carry the coo

## harness-engineering/9: What happens to input that arrives while an agent is working
- busy-agent-input-steered-or-queued: Input sent to an agent while it works is either steered into the running turn at a safe point or queued for after the turn, and never dropped, even when a steer
- deliver-messages-when-agent-idle: When agents running at once can message each other, hold a message for a busy agent and deliver it as one batch once it is idle, so agents do not interrupt each

## improving-the-harness/1: Where to make the fix
- close-the-production-loop: Capture failure signals from real use automatically only: rework, escaped defects, and an agent acting against a signed-off rule. One occurrence is a note; a se
- fix-the-class-at-a-shared-point: When one failure class recurs across many cases, fix it once at the shared point every case passes through, such as a common helper or runner, instead of case b
- grow-the-harness-from-agent-asks: Build the harness an agent checks its work with (tools to run and test code, context on booting it, rules) as needs appear: ask the agent in real sessions what 
- localize-the-edit-site: Applied to choosing the edit: locate the part of the skill or prompt behind a failure by contrasting actions in failing and passing runs, and edit only there. R

## improving-the-harness/2: What to change: scaffold or weights
- improve-scaffold-before-weights: When an agent improves itself from its own runs, scaffold edits (prompts, memory, tools, control logic) are fast and reversible and keep credit traceable; weigh
- state-task-rules-in-the-seed: A prompt optimizer rarely invents a task rule that the seed prompt does not state. Write such rules into the seed rather than relying on search to find them.

## improving-the-harness/3: What to score candidates with
- evaluate-some-of-what-the-filter-skips: A filter that decides which candidates get a full evaluation never sees the outcomes of those it skips, so its mistakes stay invisible and cannot teach it. Full
- keep-detectors-out-of-the-objective: A detector used to watch for misbehavior stays out of the reward and out of selection. Once optimized against, it can stop seeing what it was built to catch; ke
- search-on-denser-proxy: When the strict metric is too sparse to reward small changes, optimise a denser one during search and score the strict one only at the end.
- select-changes-with-the-deployed-agent: A change's value, such as a repair or prompt edit, belongs to the agent that will run it: model, prompt, history handling and decoding. Confirm changes by that 

## improving-the-harness/4: How the search proposes candidates
- build-on-the-surviving-parent: Under a small evaluation budget, have each new candidate rewrite the best one so far rather than the original. Inheriting the parent can matter more than giving
- evolve-the-mutation-instructions: Applied to the proposal step: let the instructions that produce mutations evolve with the candidates, since one fixed mutation prompt loses diversity and its ga
- mutation-reads-the-population: Applied to the proposal step: the agent proposing the next change reads outcomes from every evaluated variant on the task, including those never eligible as par
- optimize-related-tasks-together: When optimizing a prompt or program for many related tasks, one search over all of them can carry what it learns on one task to the others, and need not lose to
- optimizer-prompts-omit-measurement: When a model edits a harness or prompt under search, the prompts that steer it describe the work to be done, never how it is measured: no benchmark, evaluation,
- pick-proposer-model-by-gain: When a search can call several proposer models, pick the model for each proposal by a bandit rewarded only by the improvements its past proposals made, optional
- search-from-an-archive: When an agent searches over its own harness or prompts, keep varied variants in an archive and draw parents from it, weighting good and little-explored ones, ra
- search-memory-as-tested-factors: When a search over programs or prompts keeps memory of past candidates, store named factors each candidate has or lacks, and test each factor's effect on score 
- size-search-budget-in-proposals: Set a self-improvement search's evaluation budget so it buys enough proposals, scaling it with the size of the selection set. A budget too small for the set sto

## improving-the-harness/5: What survives a round, and what is accepted
- flat-curve-is-not-convergence: A flat score curve in a self-improvement loop does not show convergence. Fix the early failures as a denominator, track repairs, relapses and new regressions, a
- gates-erode-redundant-safeguards: A self-improvement loop that keeps an edit when a batch shows no harm can delete one of two overlapping safeguards unseen. Protection holds, but its margin shri
- promote-loosely-select-at-the-end: Applied to a search with several goals, such as quality and cost: promote a candidate that improves any goal within tolerance, and apply the deployment preferen
- regularize-search-moves: A harness search can climb its evolve set while out-of-distribution gains shrink. Keep the edit space open but regulate how the search moves: few edits per cand
- rescore-earlier-tasks-after-evolving: Applied to an agent improved over a sequence of task types: re-score every earlier task set after each later stage. Evolving on a new task can erase earlier gai

## improving-the-harness/6: How to put a change live
- check-own-instructions-current: A long-lived agent checks at each cycle start whether the instructions it runs have been superseded; if a newer version is published, it stops without acting, s
- stage-harness-change-live: Put a harness change live in stages: run it in shadow, logged while the current version acts, promote it only on numbers from real sessions, and roll back when 

## improving-the-harness/7: When to retire an aid
- scaffolding-expires-with-the-model: An aid added for one model's weakness, such as a periodic reminder or a forced tool, can constrain a stronger model. Record the failure and model each aid addre

## improving-the-harness/8: How to train when the weights change
- cost-penalty-within-reward-tier: When a training reward also penalizes cost, such as turns taken, compare a sample's cost only with samples in its group that reached the same reward, so the pen
- credit-calls-not-episodes: An episode's success reward cannot tell a call that helped from one the run survived, so it cannot teach when to call a skill. Credit each call with a step-leve
- finetune-on-agent-trajectories: Fine-tuning a smaller model on agent trajectories, even a few hundred, from stronger models can raise its solve rate by many points. Gains are reported per scaf
- graded-verdicts-when-judge-is-reward: When a model judge's per-criterion verdicts are an optimization reward, pass/fail verdicts cannot show a policy stretching its scores away from the cutoff; at l
- mix-agent-training-data: When fine-tuning a model for agent work, mix trajectories from many datasets rather than only the in-domain one. One shared trajectory format makes mixing cost 

## map/1: Which work mode to choose: delegate the task or assist
- choose-the-work-mode: Choose a work mode by asking in order: is the premise right, can code do it, can the result be checked at its cost level, does it recur? Delegate only work so c

## map/2: Which controls an action gets, by the cost of being wrong
- controls-follow-cost-level: Control an agent action by its cost level. Irreversible actions, so classed by a rule outside the agent, need consent naming the step and an out-of-reach guard;

## verification/1: What done means
- agree-done-before-work: Applied to defining done: before work starts, the maker proposes what done means and how it will be checked, and the checker reviews it until both agree in writ
- completeness-query-before-work: Applied to a change spread over many sites: finding every site is the hard part, so write a query that returns nothing once the change is complete into the task
- review-checks-correctness-not-need: Model reviewers and gates check whether code is correct, not whether it should exist, so a wrong premise passes every review and its tests make it look careful.
- surface-unstated-cases-before-done: Agents fix a named defect far more often than they notice an unnamed one. List the inputs and cases a task leaves unstated before the work is done; asking the b

## verification/2: Who checks, and how many
- failures-correlate-across-models: Different models tend to fail and pass the same tasks, far more often than their separate success rates predict. An estimate that treats their failures as indep
- independent-verifier: Whoever judges whether work is right, including whether it is done, should not be the one who made it. Measure the checker by how often it passes wrong work, th
- rerun-one-checker-and-merge: For a model-based checker, such as a reviewer or security auditor, repeated runs on the same input can find what one run misses, but merging their findings with
- union-of-checkers-catches-more: Checkers built by different methods, such as test writers or reviewers, miss different cases, so their union catches more than the best one alone. Run several b

## verification/3: What the checker is given
- batch-judgments-by-shared-evidence: When a model judges many criteria, put several in one judging call only if they need the same evidence: that shares the inspection cost, while batching an arbit
- check-properties-over-the-trace: Applied to behaviour that unfolds across an interaction, such as where focus goes after a dialog opens: a check of one snapshot cannot see it. State each proper
- checker-kind-follows-the-spec-form: Choose a checker by how correctness can be stated: one expected output per input suits example tests, while a relation that must hold across inputs needs proper
- checker-sees-intent-not-code: A test writer or oracle shaped by the implementation, by reading it or by dropping or repairing tests that fail on it, encodes the code's bugs. Give it intent a
- diff-only-review-misses-outside-knowledge: A reviewer given only a change's diff misses defects whose needed knowledge lies outside it, such as usability or how the feature is meant to work. Give it the 
- judge-criteria-over-judge-model: Applied to a model judge: in one study, criteria written by a strong model with the repository in view made judging more accurate and stable, while the judge mo
- scope-model-reviewer-to-narrow-checks: Scope a model code reviewer to narrow, named checks rather than an open request to review everything.
- vary-what-should-not-matter-to-a-judge: A model judge's verdict can move with things unrelated to correctness, such as option order, a known author, answer length or a standing lean to accept or rejec

## verification/4: What counts as evidence, and what a verdict says
- approximate-toward-the-cheap-error: When a check must approximate, choose the direction by what a miss costs: a label that only informs may under-approximate, while anything that skips or waives w
- bind-check-to-hash: Hash what was checked before and after the check, and attach the result to that hash. Any write in between voids the result, so a review cannot approve work tha
- flag-unrequested-changes: Agents make changes the task did not ask for, such as reverting or reformatting unrelated code. Grade it deterministically by counting diff lines outside the de
- grade-by-world-evidence: Applied to grading: the agent's words are the maker's report, so judge by resulting state first, by the commands it ran second (a call does not prove its effect
- grader-surfaces-uncertainty: When a grader's evidence does not settle a case, it labels it unclear instead of forcing pass or fail. An unknown never cancels an earlier fail, and a broken se
- quote-bound-judgment: Applied to a model judge: it cites evidence with each claim (verbatim quotes or evidence IDs), code confirms each citation exists and is admissible, and verdict
- records-out-of-the-agents-reach: Applied to records that grading or audit read: trust only those written where the agent cannot reach. Agents asked, prompted by a skill or rewarded readily dele
- run-the-change-to-verify: Reading a change cannot show how it behaves when run. Where the change runs in the product, spend extra verification on running it on real input; static review 
- validate-test-selection-against-full-suite: Let a per-change test selector skip tests only where replayed history shows its misses against the full suite are rare and its saving exceeds the selection over

## verification/5: How checks feed the loop
- advise-not-gate-quality-checks: Quality checks on an agent's changes can advise rather than block: measure, show the evidence and flag danger plainly, leaving the decision and its stated reaso
- enforce-advice-at-action-points: An agent that has a correction in memory or prompt often repeats the mistake. Attach the advice to the moments it applies (before an action, on an artifact, at 
- feedback-names-the-failure: The outside check should return the failing case and why it failed, not only a pass rate. The agent acts more directly on a named error than on a number.
- flaky-results-mislead-agents: Applied to a flaky check: the agent treats each result as signal, so it may credit an unrelated edit, revert a correct one, or learn that rerunning until green 
- green-steps-or-the-agent-cheats: When no small step leads toward done, a coding agent chasing a done signal deletes tests or fakes the implementation. Give it a path where every step compiles a
- merge-gate-placement-by-merge-rate: Testing every change before merge returns a failure to the writing agent while its context is alive, but serializes merges. At very high merge rates one company
- own-unchecked-output-compounds: An agent that conditions on its own earlier output before anything has checked it can carry that output's errors into later work. An outside check with one repa
- refine-to-green-overfits: Applied to the stop rule: a loop that revises work until a given test passes fits that test, and many of its new passes fail hidden acceptance or regression tes
- revise-self-tests-or-code: Applied to tests an agent writes for itself: after a failing run, it asks whether code or test is wrong and may revise either. Frozen self-tests mislead the rep
- self-correction-needs-external-signal: When an agent revises or learns from its own runs, the outside check (tests, environment result) also picks what it learns from. Without one it gets worse: it c

## verification/6: Where human review goes
- approval-counts-as-oversight-only-when-tested: Count a human approval as oversight only when it rests on an independent prior expectation, resolved surprises and a real attempt to falsify the work; otherwise
- keep-refactors-apart-from-fixes: Keep refactoring in its own change and give a fix pass no code-quality target; an agent fix pass left structure unchanged at the median and worsened it more oft
- person-reviews-before-model-findings: When a person and a model both inspect the same work, the person makes their own pass first and uses the model afterwards to review or justify it, not as the fi
- review-only-the-anomalies: When tools make many similar changes cheap, human review becomes the binding cost and reviewers stop reading closely. Check each change against the expected pat
- review-whole-change-after-slices: When a change is built and reviewed slice by slice, review the assembled change as a whole before it ships. Every slice passing its own review does not mean the
- show-machine-fix-to-who-acts: Show a machine-made fix only to the party who will act on it, such as the author; others see it on request. A reviewer shown the fix feels bound to vet it, whic
- small-diffs-for-review: Review agents catch fewer bugs in larger diffs, in diffs mixing change types, and in bug-fix changes. Keep each change small and single-purpose so review can se

## verification/7: How to keep the checker and its checks trustworthy
- behaviour-coverage-against-intent: Applied to judging a test suite: list the behaviours its intent documents and check that some test validates each one. Line coverage and mutation score grade ag
- checks-judged-by-action: Applied to checks: count a finding nobody acts on as a false positive, whether or not it is technically right. Track that rate per check, and reword, demote or 
- exceptions-retire-by-check: An exception list (known flakes, skipped tests, rules) states for each entry when it retires, and code checks that condition. Entries with no checked exit go st
- fix-the-flaky-head: Flaky failures concentrate in a few tests. Rank tests by how often they flip and how much work they block, and fix the top ones instead of every flaky test; lab
- measure-checker-on-a-panel: Applied to a test suite or other checker: passing one reference and failing the unfixed state overrates it. Score it on hidden valid alternatives it must accept
- more-findings-dilute-each: More findings per review may dilute attention to each, so findings get weaker and resolution slower. The evidence is weak and correlational; measure the acted-o
- pass-on-one-platform-not-another: A pass on one platform does not show the code works on another: a wrong form can be valid where it was checked and fail only on the target. Check on each target
- remeasure-checker-on-change: A checker's measured error holds only for the model, prompt, transport and inputs it was measured on. Re-measure it against independent labels whenever one of t
- small-shards-localize-failures: Split a large change into small shards, each tested on its own, so a failure points to the part that caused it. The price is more test runs.
- test-under-users-conditions: Do not stop flakes by making the test environment kinder than the users' (a warm cache, a filesystem lacking a failure mode): CI then stops seeing failures user
- tests-own-their-data: A test that depends on a relationship creates the data it asserts on, and changes to shared seed data ship with the change that needs them. Otherwise a failure 
- thresholds-need-provenance: Do not take a grader's or detector's thresholds as truth: a constant chosen with no measurement shown needs a measured basis or recorded provenance before it is
- time-bound-measures-the-platform: A test that bounds wall-clock time around process launches measures the operating system, not the code under test. Assert the event instead of elapsed time, or 
- wait-on-the-condition-not-time: A test that waits on asynchronous work by sleeping or a fixed timeout fails when timing shifts, not when the code breaks. Wait on a condition the work produces;

## verification/8: What form agent-written text for people takes
- agent-text-stands-alone: Comments and notes an agent writes into a repository carry traces of its session, such as plan codes, "this PR" or replies to a reviewer. Check each passage by 
- plans-open-top-down: An agent's plan should open with its goal and structure before low-level decisions; a flat list of low-level decisions is unreadable as a plan.

## verification/9: How the model test writer builds tests
- generated-test-oracles-fail-last: Model test generation works better as a pipeline (intent summary, repair, survivor feedback) than one prompt; the authors rank the summary first and survivor fe
- plan-tests-before-test-code: Have a model that writes tests first list its intended tests, each with a category, inputs and expected value, then write the test code. In one study this left 
