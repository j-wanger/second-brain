# Problem hubs, v2

13 hubs, 51 ideas (49 existing, 2 new), 29 attachments from 28 non-ideas, 1 dropped. Built bottom-up from each concept's problem sentence; the existing hubs were not used.

How to read it: each hub opens with its problem. Under it, ideas form a tree (indent = child idea). Under each idea, `+` / `-` is a finding for or against it, and `·` is a technique that implements it. *also: X* means the idea's second hub. *child of X* means the parent idea sits under another hub. NEW marks an idea added here. (fixed) marks a statement edited per the intent review.


## unchecked-verdicts

When the agent that did the work, or an unaudited model judge, decides whether it is right, wrong work passes and the loop stops early or learns from it.

- **The checker must be independent of the maker** (independent-verifier)  
  Whoever judges whether work is right, including whether it is done, should not be the one who made it. Measure the checker by how often it passes wrong work, the costliest error since it stops the loop early.
    - · Check a model grader against independent labels: Compare a model grader's verdicts with labels made without it: humans relabel a sample, or blind-labelled cases it must reproduce before activation.
  - **Grade by evidence in the world, not the agent's words** (grade-by-world-evidence)  
    Applied to grading: the agent's words are the maker's report, so judge by resulting state first, by the commands it ran second (a call does not prove its effect), and by its words only as a last resort.
  - **Self-correction needs an external signal** (self-correction-needs-external-signal) *also: repeated-mistakes*  
    When an agent revises or learns from its own runs, the outside check (tests, environment result) also picks what it learns from. Without one it gets worse: it cannot tell when to stop, and wrong success labels poison lessons.
- **A grader says when it cannot judge** (grader-surfaces-uncertainty) *also: misleading-scores*  
  When a grader's evidence does not settle a case, it labels it unclear instead of forcing pass or fail. An unknown never cancels an earlier fail, and a broken setup fails loudly instead of silently falling back.
- **A model's verdict must cite its evidence, checked by code** (quote-bound-judgment) *child of derived-knowledge-checkable-against-origin*  
  Applied to a model judge: it cites evidence with each claim (verbatim quotes or evidence IDs), code confirms each citation exists and is admissible, and verdicts code can compute (such as ordering) come from code.
    - · Give records short local IDs in the prompt: When a model must refer to stored records, swap long IDs for small integers before the prompt and map them back after. [weak fit: both keep model references tied to real records]
- **A check holds only for the exact bytes it saw** (bind-check-to-hash)  
  Hash what was checked before and after the check, and attach the result to that hash. Any write in between voids the result, so a review cannot approve work that changed under it.

Also relevant here (primary elsewhere): feedback-names-the-failure.

## repeated-mistakes

When an agent has failed, been corrected, or solved a similar task before, it repeats the same mistake or re-derives the same fix.

- **Reflect in words after a failure** (verbal-reflection-on-failure)  
  After a failed attempt, have the agent write a short diagnosis of why it failed and give that, not the raw log alone, to the next attempt. Learning happens in the prompt, not the weights.
- **Feedback names what failed, not just a score** (feedback-names-the-failure) *fixed; child of self-correction-needs-external-signal; also: unchecked-verdicts*  
  The outside check should return the failing case and why it failed, not only a pass rate. The agent acts more directly on a named error than on a number.
- **Distill reusable lessons from successful runs** (induce-routines-from-successes) *child of capture-now-organize-later; also: store-fills-with-the-wrong-things*  
  Organize successful runs into a few reusable lessons (routines with placeholders, or a verified tool) for later tasks. Test them against the raw runs they came from; raw sometimes wins.
    - + Abstract memory transfers, concrete memory misleads (fixed): Experience stored in general form (working habits, steps with placeholders) transfers to unseen tasks and domains. [supports general form; also bounds it: concrete wins on near-duplicates]
- **Advice must be checked where it applies, not just held in context** (enforce-advice-at-action-points)  
  An agent that has a correction in memory or prompt often repeats the mistake. Attach the advice to the moments it applies (before an action, on an artifact, at delivery) as a check that can send work back.
    - + Advice works best as a checklist run before acting (fixed): The agent runs the advice itself, as a short checklist before each risky action (intent, reversibility, scope), loaded at session start; this beat safety facts in memory or principles in the agent file.

Also relevant here (primary elsewhere): self-correction-needs-external-signal.

## missing-information

When the information an agent needs was never given or the request is ambiguous, it acts on an invented or guessed answer instead of saying so or asking.

- **Say it is missing instead of inventing it** (abstain-when-unsupported) *also: stale-or-conflicting-facts*  
  When needed information was never given or a premise is false, the agent should say so rather than invent. Knowing a fact changed does not stop agents accepting a question that assumes the old one.
  - **Ask before acting when the task is ambiguous** (ask-before-acting-when-ambiguous)  
    Before acting on an ambiguous task, raise the gap as one question aimed at a specific unknown, not a generic one, and store the answer. It helps least once notes exist, because confident notes stop the agent asking.

## stale-or-conflicting-facts

When stored facts change or disagree, the agent acts on the old, false or wrong-condition one, and facts derived from it stay live.

- **When memories disagree, pick the one fit for the query** (memory-fit-for-use)  
  A stored memory is valid for a query only if it is current, true and applies to the query's condition. Newest-wins is right only for real updates; a later false claim must not overwrite a fact, and conditional values coexist.
  - **Remove superseded facts before the agent sees them** (drop-stale-before-exposure)  
    Agents do not reliably let a newer fact override an older one, even with both in view, and least when the change is only implied. Stale memory can do worse than none; retire it before exposure.
    - **A change can make dependent facts stale too** (propagate-invalidation)  
      A change or deletion can invalidate what depends on it: an injury changes the commute; a deleted fact survives in summaries built from it. Record dependencies; mark dependents stale, or unknown when nothing replaces them.

Also relevant here (primary elsewhere): abstain-when-unsupported.

## derived-memory-drifts

When memory holds notes, summaries or rewrites in place of the record they came from, errors compound, detail is lost, and nothing can be checked against the source.

- **Derived knowledge must be checkable against its origin** (derived-knowledge-checkable-against-origin)  
  Anything derived, such as a note, summary or view, points back to its origin and never replaces it, so it can be checked and corrected later, not only when written.
  - **Build each summary from raw records, not earlier summaries** (derive-from-raw-not-prior-summaries)  
    A writer building new notes reads the raw records, not its own earlier summaries; summarising summaries compounds their errors.
  - **Store raw text; use summaries only to find it** (raw-value-summary-key) *also: memory-recall-misses*  
    In retrieval, return the raw text. Summaries and extracted facts lose information, so they serve only as extra keys that lead back to it.
  - **Note only what the primary record cannot show** (note-what-the-record-lacks)  
    When a full record already exists, such as git history, rebuild views from it and write notes only for what it cannot show, such as rejected alternatives.
- **Memory adds and retires entries; it never rewrites them** (append-only-memory)  
  New facts are added and linked to related old ones; old entries are marked invalid or removed whole, never edited in place. Repeated model rewriting loses value even when fed perfect input.

## store-fills-with-the-wrong-things

When an agent curates its own memory, the store fills with one-offs and unproven notes chosen without hindsight, and nothing decides what to retire.

- **A note is a bet on future usefulness** (note-is-a-bet)  
  Each note is a prediction that it will be useful later. A few well-chosen notes beat many, and later outcomes settle the bet: retire notes whose use leads to bad results.
    - + Agents follow what memory tells them, errors included: Agents copy retrieved past runs and follow plausible memory advice, wrong or not, and rarely recover after following it. [wrong memory is followed, so admission and retirement decide outcomes]
  - **Decide at write time whether something is worth storing** (gate-writes-by-expected-lifespan) *fixed*  
    The bet is placed before writing: skip material unlikely to be needed again for this user (a one-off chat) so a fixed budget keeps what their ongoing work needs. A gate that guesses poorly does worse than storing everything.
- **Capture now, organize later** (capture-now-organize-later)  
  Recording and organizing are separate jobs done at separate times. Capture cheaply while working; organize in a later pass.

Also relevant here (primary elsewhere): induce-routines-from-successes, knowledge-moves-between-layers, write-provenance-gate.

## memory-recall-misses

When an agent draws on stored memory, it misses the relevant item, gets it at the wrong moment, or is misled by what it got.

- **Memory is index, retrieve, read** (memory-index-retrieve-read)  
  Any memory system splits into a few operations: form (what unit, what key), evolve (consolidate, update, forget), retrieve (what query, when), read, and govern (validate, audit, roll back). Placing designs on these makes them comparable.
    - · Query memory with the agent's plan, not the task text: Have the agent write a short plan first and retrieve memory with that plan as the query, so lessons match the intended approach rather than the task's surface wording. [weak fit: the retrieve stage's query; no idea on query construction]
  - **How the agent reads what it retrieved is its own stage** (reading-is-a-stage) *NEW; also: context-budget*  
    Retrieving the right item does not mean using it: irrelevant neighbours mislead, and more retrieved items can hurt. How the agent reads retrieved material (filter it, note each item, allow "nothing relevant") is a design choice of its own.
      - + More context lowers accuracy: A model reads worse as irrelevant material around the evidence grows, even when everything fits in the window. [more retrieved items can hurt]
      - · Take a note on each retrieved item before answering: Before answering from retrieved material, write a short note on each item, allowing "nothing relevant".
- **Combine keyword, semantic and entity search** (hybrid-retrieval)  
  Rank stored items by several signals at once (keyword match, embedding similarity, shared entities) rather than one, since each misses what the others catch.
- **When memory is used is a design choice of its own** (memory-timing-schedule)  
  Memory can act never, once at task start, on a trigger, on the agent's request, or every step. That schedule is its own choice; short- and long-term memory are just different schedules.
    - · Use memory only after a memory-free attempt fails: The trigger is failure: run first with no memory, and retry with memory only if that attempt fails.

Also relevant here (primary elsewhere): raw-value-summary-key.

## context-budget

When everything the agent might need competes for a fixed context window, loading too much costs tokens and accuracy, and dropping too much loses state the work needs.

- **Keep what is loaded every turn small** (keep-loaded-context-small)  
  Whatever is loaded into context on every turn stays small. It costs tokens every time, and its errors spread to everything the agent does.
    - + More context lowers accuracy: A model reads worse as irrelevant material around the evidence grows, even when everything fits in the window.
    - - Retrieved memory trades accuracy for cost: When history fits in the window, sending all of it is usually more accurate than retrieval memory, except for pinpoint lookups where retrieval can win. [when history fits, full context is usually more accurate; small context buys cost, not accuracy]
    - · Keep only the latest lessons in working memory (fixed): Across retries of one task, carry a small window of the latest diagnoses as content, not a growing log, to stay within the context limit.
    - · Subagents start without memory (fixed): A newly created subagent gets no copy of the parent's memory by default.
  - **Keep the always-loaded layer small** (small-always-loaded-layer) *fixed*  
    Across sessions, the always-loaded layer holds an index and pointers, not content; the rest is fetched on request, which works only if the agent reliably fetches it.
- **Save working state before context is lost** (persist-state-before-context-loss)  
  Before context is dropped by eviction, compaction or a session end, the agent writes what it must keep to durable storage, so the work can continue from it.
    - · Checkpoint progress at milestones, read it on resume: The agent writes at its own milestones a short entry: why this line of work exists, progress so far, what this step added.
    - · Warn the agent before its context fills: The trigger is a context-use threshold: when it is passed, the system warns the agent, which then writes down what it must keep.
- **Knowledge moves between layers, both ways** (knowledge-moves-between-layers) *also: store-fills-with-the-wrong-things*  
  Knowledge moves up layers as it proves useful, and detail moves back down when it is no longer needed, leaving a link behind.

Also relevant here (primary elsewhere): reading-is-a-stage.

## agent-changes-what-steers-it

When an agent can change state that later steers it (memory, files, its own schedule), one bad write or runaway loop keeps acting after the moment that caused it, with nothing outside to stop or undo it.

- **Agent-writable persistent state is an attack surface** (agent-writable-state-is-attack-surface)  
  Persistent state an agent both loads and writes lets one poisoned write act in later sessions. Every write path counts, including compaction summaries and skill creation; state that runs as code bypasses text defenses.
    - · Diff persistent state before and after a run: Snapshot the files an agent can change, run it, then diff them, so every change to persistent state is recorded and can be checked or rolled back. [records and undoes agent writes]
- **Tag every memory write with its source and gate on it** (write-provenance-gate) *also: store-fills-with-the-wrong-things*  
  Record where each memory entry came from. Accept writes only from trusted sources (the owner, graded outcomes), keep untrusted text out of compaction summaries, and rank untrusted entries lower at retrieval.
- **A memory repair must remove the bad and keep the good** (selective-repair)  
  Score a cleanup on both sides: the bad entry no longer acts as guidance, and every required good entry survives. Wiping the store passes a removal check, and collateral deletion is the common failure.
- **Enforce spend and stop limits outside the agent** (limits-outside-the-agent)  
  An agent that can schedule its own next task needs its budget and stop switch held by something it cannot change. Otherwise spend is open-ended.

## wasted-model-calls

When a model call does work that code, or idle time before the question, could do, you pay more, wait longer and get less predictable results.

- **Deterministic first: code before model judgment** (deterministic-baseline-first)  
  Where code can do a step, use code rather than model judgment. Build the rule-based version first and add a model call only if it beats that baseline; where both run, cheap code checks gate the paid model step.
    - · Check memory rules with code, not a model: Applied to memory writes: code at the boundary enforces size budgets, depth, read-only files, well-formed updates and duplicates.
    - · Pick tests by rule, each naming what it guards: Applied to test selection: run a fixed floor of tests, plus changed tests, plus direct importers of changed code. [weak fit: no model alternative in play]
- **Digest the context before the question arrives** (precompute-before-the-question)  
  When the context is known before the question, spend idle time turning it into a digest of likely-needed inferences, steered by example questions. The later answer is cheaper.

## unattributed-results

When a system with several parts scores higher or fails, you cannot tell which part, stage or confound produced the result.

- **Add one ingredient at a time to see what each does** (ablation-ladder)  
  Score a system as a ladder: baseline, then each ingredient added separately. Part of a reported gain often comes from a better prompt or extra compute, not the feature named.
    - · Inject at different steps to see where memory takes hold: The ingredient is the injection step, with the text fixed: memory at step 1 shows entry, at every step shows propagation, from a later step shows recovery.
    - · Measure whether earlier tasks help later ones: The ingredient is memory of earlier tasks: run tasks in order and score each with and without it.
    - · Give the ingredient perfectly to find the ceiling: The rung is the ingredient supplied perfectly. If even perfect content adds little, the bottleneck is applying it, and improving the element is wasted work.
    - · Add one irrelevant item and measure the damage (fixed): The added ingredient is one unrelated record in an otherwise fixed prompt; the change in output, and ideally in outcome, shows how much stray context moves the agent.
    - · Make clean and noisy versions of the same input: The ingredient is input noise: build a clean and a noisy version from the same underlying content, so the pair differs only in noise.
- **Score finding separately from using** (separate-retrieval-from-use) *also: ground-truth-unknown*  
  When an agent fails, check first whether it found the needed information and then whether it used it. "Never read" and "read and ignored" need different fixes.
    - · Probe knowing, resisting and acting separately: Using a found fact splits further: stating it, rejecting a question built on its old value, and applying it unasked.
- **Run each later stage on its own copy of a verified state** (fork-state-per-stage)  
  Snapshot the state after a stage and verify it, then run each later stage on a separate copy. A failure in one stage cannot then spoil the measurement of another.

## misleading-scores

When a single reported score is taken at face value, it overstates the system (leakage, selection, noise, hindsight) or hides the failures that matter.

- **Record every attempt before it runs, failures included** (preregister-runs-keep-failures)  
  Write down every run before it starts and keep each outcome, including skips, timeouts and infrastructure failures, then audit the wins for shortcuts. A score from runs chosen afterwards cannot be trusted.
- **Keep evaluation data out of what the agent learns or sees** (freeze-memory-before-scoring) *fixed*  
  Memory an agent learns must not use test labels or gold answers, and any helper that prepares its context or simulates the user must see no more than the agent may. Otherwise test information leaks in. Learning online over unlabeled test inputs is a separate setting; report it as such.
- **Report run-to-run spread before ranking** (small-gaps-need-intervals)  
  Run repeats or compute intervals and report the spread with each score. On a few hundred items, gaps of a few points are often noise, and a ranking without spread cannot tell.
- **Score an online decision on what it knew then** (score-decisions-as-made)  
  When a system decides as a stream goes by, grade each decision as it stood at that moment, and measure its effect by re-running with it in place. Labels revised later and outcomes simulated after the fact overstate it.
- **Score the final state, not the best turn** (score-final-state)  
  In a multi-turn run, judge what holds at the end. Crediting a check that passed in any turn rewards work that was right once and later broken.
- **Score per class, not one combined number** (no-weighted-composite-score)  
  Report a result per question or task class, not as one combined score. Weights are knobs, and an average hides a change that helps one class and hurts another.
- **Doing nothing passes every prohibition** (obligations-before-prohibitions)  
  Score what a system must do as the headline, and what it must not do as a guard. A system that does nothing, or a test that asserts nothing, passes every prohibition.
- **Multiple choice hides failures that open answers show** (open-output-over-multiple-choice)  
  Score the agent on the kind of output it gives in real use, not on picking among offered options. Choices hint at the answer and hide failures that open output exposes.
- **Count the feedback rounds an agent needs** (count-feedback-rounds)  
  Score how many correction rounds an agent needs before it succeeds (first try, within two), not only whether it ends correct. A final pass hides costly back-and-forth.

Also relevant here (primary elsewhere): grader-surfaces-uncertainty.

## ground-truth-unknown

When test ground truth is decided after the fact or checked at one moment, you cannot score exactly whether the agent found, kept and correctly used the right item.

- **Plant known items to score exactly** (planted-ground-truth)  
  Hide known items with labelled locations inside realistic filler, so both whether they were found and whether the final answer is right can be scored exactly.
    - · Score how each hidden requirement surfaced: The planted items are requirements left out of the request. Each is scored by how it surfaced: met unasked, drawn out by a targeted question, or told by the user.
- **Test memory over time, not once** (evaluate-memory-over-time) *NEW*  
  Score memory at several points as facts are added, changed and aged out, not in one snapshot. A single scored run cannot show a fact never stored, evicted early, buried, or used after it went stale.
    - · Ask the same task before, right after, and long after the evidence: The ingredient is time: ask the same task before its evidence appears, right after, and after unrelated history piles up.
    - · Check each fact stays stored for as long as it is needed: The planted facts each have a span in which they are needed. Check the store itself at points inside that span: a fact evicted before its span ends is a failure even if no question hit it.
    - · Change the ground truth, then retest: To learn whether stored context goes stale and hurts, learn, test with memory frozen, then change the ground truth, learn again and retest.
    - · Plant superseded facts and score whether they are used: The planted items include facts later changed or deleted; each question lists what must not appear, and use of a stale fact is scored apart from recall.

Also relevant here (primary elsewhere): separate-retrieval-from-use.
## Dropped

- **The agent asks for its next step** (agent-requests-next-step): not a concept. It lifts a 2023 loop-plumbing detail from MemGPT to a pattern.

## Ideas with no clean hub

- **memory-index-retrieve-read**: a vocabulary for comparing memory designs, not a fix for a failure. Its problem sentence is about describing systems, so it sits in memory-recall-misses only as a frame (and as parent of reading-is-a-stage). It is closer to a map than an idea.
- **limits-outside-the-agent**: runaway spend and loops. Placed in agent-changes-what-steers-it by stretching that hub to cover "its own schedule"; no other idea shares the problem. Either a one-idea hub (runaway agents) or a sign that hub is really "the agent controls its own guardrails".
- **precompute-before-the-question**: a latency/cost idea that fits wasted-model-calls only loosely (it moves model work earlier rather than replacing it with code).
- Weak attachments, not ideas: plan-as-retrieval-query (no idea on how to build the retrieval query), short-id-aliasing (no grounding idea; placed under quote-bound-judgment), rule-based-test-selection (deterministic-first with no model in play).

## Hubs that overlap

- **stale-or-conflicting-facts / ground-truth-unknown**: the same failure from the build side and the test side. evaluate-memory-over-time and its probes test exactly what drop-stale-before-exposure and propagate-invalidation fix.
- **store-fills-with-the-wrong-things / agent-changes-what-steers-it**: both are about admission control on memory writes. gate-writes-by-expected-lifespan (gate on usefulness) and write-provenance-gate (gate on trust) are two gates on the same write path.
- **store-fills-with-the-wrong-things / derived-memory-drifts**: both are "memory degrades over time"; one by what is kept, the other by how it is rewritten. append-only-memory could sit in either.
- **unchecked-verdicts / repeated-mistakes**: the external signal links them. self-correction-needs-external-signal and feedback-names-the-failure each belong to both.
- **context-budget / memory-recall-misses**: long-context-degrades and reading-is-a-stage are one finding seen from both sides (too much in context vs too much retrieved). memory-trades-accuracy-for-cost cuts against both.
- **unattributed-results / misleading-scores**: both are "the number does not mean what you think"; the split is cause (which part) vs face value (how much). Defensible but thin.
