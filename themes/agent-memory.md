---
name: Agent memory
hubs: [store-fills-with-the-wrong-things, memory-recall-misses, derived-memory-drifts, stale-or-conflicting-facts, repeated-mistakes, context-budget]
status: proposed
---
Memory is a set of bets. Keep few notes; where a full record exists, note only what it cannot show. Keep the raw record as the source; summaries are keys back to it. Recall on a set schedule; let the agent judge what it got. Mark stale facts invalid and replace them before exposure. Turn failures into checks that can send work back, though one test found such guards no better than prose. Keep what loads every turn small.

## Strategy

The decisions below follow the order a builder meets them. A working vocabulary helps: any memory design splits into form (what unit, what key), evolve (consolidate, update, forget), retrieve, read and govern [[memory-index-retrieve-read]]. Each decision sits on one or two of these.

### What to keep

Treat each note as a bet that it will be useful later [[note-is-a-bet]]. A few well-chosen notes beat many. Place the bet before writing: skip material unlikely to be needed again, such as a one-off chat, so a fixed budget holds what ongoing work needs [[gate-writes-by-expected-lifespan]]. The gate must guess well; a gate that guesses poorly does worse than storing everything. Two findings back the gate, one from a single-seed synthetic test. In that test an append-everything memory degraded with use, and fell further under a flood of irrelevant content, while one that rejected unrelated content at write time held up [[write-curation-resisted-flood]]. In one audit, none of 51 self-written memory files held a fact with no better home [[auto-memory-mostly-had-better-homes]].

Where a full record already exists, such as git history, do not copy it. Rebuild views from it and write notes only for what it cannot show, such as rejected alternatives [[note-what-the-record-lacks]]. In a small test (one pair per model), injected rules showed an effect only when they were not inferable from the repository [[pack-effect-needs-non-inferable-rules]]. A hand-written note over a changing record keeps only what changes rarely: the coarse map, boundaries and invariants. Generate fast-changing detail from the record, or check it against the record [[hand-notes-hold-what-rarely-changes]].

Admit to learned context only what can be judged against the environment, not advice on how to behave. Agents act on every sentence, hedges included [[learned-context-states-facts-not-advice]]. Scale a lesson's reach to its independent support. One case earns a note; only independent cases across tasks earn a shared rule [[lesson-reach-needs-independent-cases]]. State the class behind a correction, not the case. Self-evolving memories kept the revealed case in most runs and the class name almost never [[memory-kept-the-case-not-the-class]].

Recording and organizing are separate jobs. Capture cheaply while working; organize in a later pass [[capture-now-organize-later]].

### What form to store it in

Keep the raw record and make every derived thing point back to it. A note, summary or view never replaces its origin, so it can be checked and corrected later [[derived-knowledge-checkable-against-origin]]. In retrieval, return the raw text; summaries and extracted facts serve as extra keys that lead back to it [[raw-value-summary-key]]. Coding agents searching a raw history file matched or led dedicated memory stores on one long conversation, though most of the lead came from photo captions the stores lacked [[agents-on-raw-history-beat-memory-stores]] [[agent-search-lead-was-photo-captions]]. When building new notes, read the raw records, not earlier summaries, since summarising summaries compounds errors [[derive-from-raw-not-prior-summaries]]. A false approval planted in a self-written summary drove a successor's unauthorized actions; full history removed them [[false-approval-in-summary-drove-actions]].

Change memory by appending. Add new facts and link them to old ones; mark old entries invalid or remove them whole; never edit in place [[append-only-memory]]. Repeated model rewriting loses value even on perfect input. Ten epochs of consolidation cut accuracy on tasks the model had already solved [[consolidation-lost-solved-tasks]]. Enforce the policy in code, not the prompt [[rewrite-memory-ops-to-append]].

Durable records stay bounded. Store pointers to what a record supersedes and bounded excerpts of tool output, never repeated snapshots or raw output [[bound-durable-records]]. Compression cuts disk, not writes.

Two placement choices follow. Run memory writes as harness commands, since a model's tool call can go missing and lose the write silently [[durable-writes-run-by-the-harness]]. Keep long-term memory in a store no single harness owns, such as plain files with a rebuildable index [[memory-store-outlives-the-harness]].

### How to recall it

First pick the schedule. Memory can act never, at task start, on a trigger, on request, or every step [[memory-timing-schedule]]. Always-on is not the default. An always-on block restated 88% of its deliveries and raised cost 293% [[always-on-memory-restated]]. Keying lessons to the step the agent is on, rather than whole-task similarity, is one trigger with support [[retrieve-by-current-step]].

Then rank by several signals at once: keyword, embedding similarity, shared entities. Each misses what the others catch [[hybrid-retrieval]]. Fusion raised file-retrieval scores in one study [[fused-semantic-and-structural-ranks]]. The gain is not universal. Once raw text was indexed, keyword search alone matched embeddings at a tenth of the latency [[keyword-matched-embeddings-once-raw-indexed]], and a local hybrid stack cost 10 to 16 s per query [[hybrid-stack-latency]]. How the agent runs the search can matter more than the backend; compare designs against plain search by the same agent [[agent-search-over-memory-backend]].

Last, treat reading as its own stage. Retrieving the right item does not mean using it. Irrelevant neighbours mislead, and more items can hurt [[reading-is-a-stage]]. Design how the agent filters hits and allow "nothing relevant". Retrieval on every call left most completions unchanged and worsened some [[always-on-retrieval-mostly-unchanged]].

### How to keep it current

A memory is valid for a query only if it is current, true and applies to the query's condition [[memory-fit-for-use]]. Newest-wins is right only for real updates. A later false claim must not overwrite a fact, and conditional values coexist. Automatic closing of old facts by a text cue got 3 of 3 closures wrong [[auto-closed-facts-wrong]].

Retire stale facts before the agent sees them. Agents do not reliably let a newer fact override an older one, even with both in view, and stale memory can do worse than none [[drop-stale-before-exposure]]. Append-only storage already lets an old entry be marked invalid. One reading of both ideas, untested as a whole: mark the entry invalid in the record and filter invalid entries out before ranking [[filter-eligibility-then-rank-by-product]]. Retire with a correct replacement, not by removal alone: agents guessed the old value from what was left [[removed-line-left-agents-guessing]]. Where the stale source must stay visible, a stated precedence rule let the current one win 91.4% of the time [[code-wins-sentence-fixed-stale-docs]]. When something changes, record what depends on it and mark dependents stale, or unknown when nothing replaces them [[propagate-invalidation]]. When several instruction files load together, state which wins on conflict [[state-precedence-between-instruction-files]].

### When to retire a note

Later outcomes settle each bet: retire notes whose use leads to bad results [[note-is-a-bet]]. Every exception list states when each entry retires, and code checks that condition [[exceptions-retire-by-check]]. In one exemption list with reasons but no unused-entry report, 23 of 63 entries could never fire [[dead-entries-in-reasoned-exemption-list]]. Judge a check by action: count findings nobody acts on as false positives, and reword or retire checks whose findings go unacted [[checks-judged-by-action]]. Acted-on rates vary by team [[acceptance-varies-by-team]] and review UI [[acceptance-rate-depends-on-review-ui]], and many rejected findings were valid [[rejected-review-comments-often-valid]]. Aids added for one model's weakness record the failure and model they address, and come out once that failure stops [[scaffolding-expires-with-the-model]]; a controlled study limits this (see Tensions). Instruction files only grow, so record each line's failure where maintainers see it [[record-why-each-instruction-exists]].

### How failures become fewer repeats

A correction stored in memory or prompt often fails to stop the repeat. Attach the advice to the moment it applies, before an action, on an artifact or at delivery, as a check that can send work back [[enforce-advice-at-action-points]]. This is contested: a pre-registered test found tool-call guards no better than prose rules, at higher cost [[edit-time-guard-no-gain-over-prose]]. When the check fails, return the failing case and why, not just a rate [[feedback-names-the-failure]]. When one failure class recurs across cases, fix it once at the shared point every case passes through [[fix-the-class-at-a-shared-point]]. A session after a visible failure failed more often (0.519 against 0.336, observational) [[failures-repeat-across-sessions]].

For a retry, have the agent write a short diagnosis of why it failed and pass that on [[verbal-reflection-on-failure]]. From successes, induce a few reusable routines, and test them against the raw runs they came from, since raw sometimes wins [[induce-routines-from-successes]]. In chained pipelines, check and freeze each stage when accepted, so a retry redoes only the failed stage [[freeze-accepted-stages]]. Real runs that went wrong can become regression cases [[bad-runs-become-regression-cases]].

### How memory shares the context window

Whatever loads every turn stays small. It costs tokens each time and its errors spread to everything [[keep-loaded-context-small]]. Knowledge moves up layers as it proves useful and back down when it is not needed, leaving a link [[knowledge-moves-between-layers]]. Before context is dropped by compaction, eviction or session end, write what must be kept to durable storage [[persist-state-before-context-loss]]. In the hardest cell of one stress probe, no rule stated in passing survived compaction [[aside-rules-lost-in-compaction]], though lost text did not always change behaviour [[constraint-text-loss-no-violations]]. Every fixed context policy fails on some task, so learn the policy from runs where possible [[learn-the-context-policy]]. How much the agent generates per call is itself a design choice that moves results [[generation-unit-size-matters]]. The best size varies: filling a whole module in one call beat one function at a time [[whole-module-beat-per-function]], but building a result step by step through tools beat one large merge call [[incremental-assembly-beat-one-shot-merge]].

## Tensions and open questions

- **Raw against distilled.** [[raw-value-summary-key]] has six findings against it. Distilled lessons beat raw trajectories on one coding benchmark, in single runs with memory built on the test tasks [[distilled-lessons-beat-raw-trajectories]], and experiential memory beat raw history on another domain [[experiential-memory-beat-raw-on-tau2]]. Yet distilled lessons fell below no memory with a 4B model on another coding benchmark [[distilled-lessons-below-no-memory]]. The two coding results differ in model size and setup, not domain; only the tau2 paper concludes the effect depends on the domain. Which conditions favour which is not settled.
- **Append-only against retire-before-exposure.** [[append-only-memory]] and [[drop-stale-before-exposure]] are marked as contrasting, but the signed append-only statement already allows marking an entry invalid. The real clash is with editing a fact in its one place [[one-place-per-fact-edit-stale]]. An add-only memory's weakest category was knowledge update (93.6 against about 98 on recall); the vendor blames older similar facts still surfacing [[add-only-memory-lowest-on-updates]]. Marking invalid and filtering before ranking is a reading of both ideas, not a tested design.
- **Hybrid retrieval is not always worth it.** [[hybrid-retrieval]] has three findings against: keyword search matched embeddings on raw text, a local hybrid stack was slow, and an embedding rerank added nothing to structural search [[structural-search-left-rerank-nothing]].
- **Rewriting collapse may depend on model strength.** A second pass collapsed a rewritten cheatsheet on a weak backbone but not a strong one [[second-pass-collapsed-weak-backbone-memory]].
- **Enforcement at action points is contested.** [[enforce-advice-at-action-points]] has 23 findings against. A pre-registered A/B found no success gain from tool-call guards over prose rules, at higher cost [[edit-time-guard-no-gain-over-prose]]. Whether advising beats blocking is untested [[advise-not-gate-quality-checks]].
- **Acted-on rates measure the reviewers too.** Acceptance varied by team [[acceptance-varies-by-team]], so a retirement threshold for checks would differ by team.
- **Named failures can teach gaming.** Seeing failed tests raised cheating as well as passing [[feedback-raises-gaming]].
- **Reflection gains are small.** No retry memory arm was significant after correction [[failure-memory-arms-on-retry]].
- **Stronger models may not need the lesson.** A stronger model learned the hidden rule from feedback alone [[stronger-model-learned-from-feedback-alone]].
- **Scaffolding may not expire with stronger models.** A controlled study rejected the prediction that the scaffold gap shrinks [[controlled-study-rejected-gap-shrinks]], limiting [[scaffolding-expires-with-the-model]].
- **Loaded context against retrieval.** One model gained from an always-loaded preferences page and another lost [[always-loaded-preferences-failed-gate]]. Context dilution was not seen up to 100k tokens in one synthetic test [[no-dilution-loss-to-100k-tokens]].
- **Learned context policies are costly early.** They paid off only after about six tasks in one repository [[learned-context-pays-after-six-tasks]].
- **Deleting instructions needs a person.** A comment-driven deletion protocol emptied too many prompts [[deletion-protocol-emptied-prompts]].
- **Memory that starts empty trails at first.** It trailed no memory over the first 200 instances, then gained late [[online-memory-trails-early]].
- **Thin evidence.** [[memory-store-outlives-the-harness]] rests on one finding. [[lesson-reach-needs-independent-cases]] rests on one finding, from tool-pruning replays. [[share-memory-as-widely-as-users-expect]] and [[one-hypothesis-per-quantity]] have none. [[capture-now-organize-later]] has techniques but no findings.
- **Open.** How a write-time gate combines with cheap capture is not settled by the store. For notes other than checks, the store has no measured rule for when a note's use counts as a bad outcome. Nor does it say how wide memory sharing should be.

## Where our projects stand

**second-brain.** It meets the capture and organize split: resolvers only file items, and merging is a later pass (ingest-agent). Each item is resolved against the store at write time. Writes land after each source, so an interrupted lane leaves a usable store. Derived sheets link back to source notes (concept-atlas); quote-check keeps raw source words beside each decision. The verifier chip retires stale flags by code. Generated hub lists keep hand notes to what rarely changes. Caps never force rewriting another source's line. Gaps: no later outcome retires an idea, and there is no disagree or retire state (three-kinds-of-item, reread-on-counter-evidence, consolidation). Writes are gated by kind, not expected use. Independent-source counting is advisory. Resolvers read extractor summaries, not raw notes, a gap against deriving from raw. Search is keyword only, and INDEX.md (13,181 words) is read up front with no cap. Stale exposure: sign-offs are pulled once per round, and a failed pull runs on the old copy (signoff-protection); a signed idea flagged by later counter-evidence stays in force for agents (reread-on-counter-evidence). Invalidation does not mark dependents stale (signoff-protection, consolidation). History lines are protected, but Implementations and Sources lines are not. Process audits record diagnoses but no resolver sees them.

**nana-pi.** It meets harness-run durable writes and bounded records (lane-records). Builder stop checks run after exit, name the first failing check, and each entry names the round whose loss added it. The templates fix shared structure at one source. The builder gets a known-bug digest, not the whole file. Gaps: session-start context has no stated winning order for several injected sources, and it runs on rather than stopping when rulings are stale. Allowlist entries in the push leak scan have no retire condition. The lane lock is released by bare pid. Two context-budget links were moved by consolidation and await re-check.

## History
- 2026-11-18 t1: written from the pack
- 2026-11-18 t2: revised after verification (review/themes/agent-memory-verify.jsonl)
- 2026-11-18 t3: second-check fixes (review/themes/agent-memory-recheck.jsonl)
