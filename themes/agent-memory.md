---
name: Agent memory
status: proposed
---
Build memory only where it beats raw history, which is contested. Memory is a set of bets. Write few notes, gated by expected reuse. Where a full record exists, note only what it lacks. Keep raw records as the source, summaries as keys, though distilled memory beat raw in several studies. Change the store by appending and marking entries invalid. Recall on a schedule. Retire stale facts before exposure and propagate the change. Test distilled lessons against raw runs.

## Strategy

Any memory design splits into form (what unit, what key), evolve (consolidate, update, forget), retrieve (what query, when), read, and govern (validate, audit, roll back), which makes designs comparable [[memory-index-retrieve-read]]. In one study the form step carried most of a memory's gain: a phased document resolved 26.9% against 24.9% without memory [[phased-document-carried-memory-gain]]. What enters the window each turn, recalled memory included, belongs to context engineering; this theme covers the store.

### Whether to build memory

Build memory only where it beats sending the raw history whole to the same reader. While history fits the window, raw history usually matches or beats memory on accuracy; memory can pay beyond the window or in cost [[memory-must-beat-raw-history]]. On weekly recall, memory agents beat full context truncated to a budget, 71.8 against 27.5 at best [[memory-agents-beat-truncated-full-context]]. It is not settled: retrieval with a cloud embedder beat full context, 53.4% against 49.8% [[rag-ties-full-context]], and one memory build cost more than a whole full-context rollout, paying back only after 372 to 596 questions, a mixed finding [[memory-build-pays-back-late]].

### What to keep

Treat each note as a prediction that it will be useful later. A few well-chosen notes beat many [[note-is-a-bet]]. One finding limits this: a playbook that kept accumulating bullets beat a concise optimized prompt on two benchmarks [[playbook-beat-prompt-optimizer]]. Place the bet before writing: skip material unlikely to be needed again for this user, such as a one-off chat, so a fixed budget keeps what ongoing work needs [[gate-writes-by-expected-lifespan]]. No finding tests the idea's clause that a poorly guessing gate does worse than storing everything. Two findings back gating itself. An append-everything memory degraded with use and fell further under a flood of irrelevant experience, while one rejecting unrelated content at write time held up [[write-curation-resisted-flood]]. Of 51 memory files a coding agent wrote over six months, none was a fact with no better home [[auto-memory-mostly-had-better-homes]].

Where a full record already exists, such as git history, rebuild views from it and write notes only for what it cannot show, such as rejected alternatives [[note-what-the-record-lacks]]. In a small test, injected project rules showed an effect only when the repository could not reveal them [[pack-effect-needs-non-inferable-rules]]. A hand-written note over a changing record keeps only what changes rarely: the coarse map, boundaries and invariants, often stated as absences. Fast-changing detail is generated from the record or checked against it [[hand-notes-hold-what-rarely-changes]]. In one codebase over 283 sessions, stale specs were the main failure [[codified-context-usage-and-upkeep]].

Admit to learned memory only claims that can be judged against the environment, not advice on how to behave; agents act on every sentence, hedges included [[learned-context-states-facts-not-advice]]. Two of its four findings bear on behaviour, both small: general advice left output unchanged in tiny pilots [[general-advice-playbook-no-effect]], and on one six-run eval a line saying the model's remembered framework knowledge is wrong for this project worked 6 of 6 times [[telling-model-its-memory-is-wrong]].

Record and organize separately: capture cheaply while working, organize in a later pass [[capture-now-organize-later]].

### Who may write

Record where each entry came from. Accept writes only from trusted sources, such as the owner or graded outcomes; keep untrusted text out of compaction summaries; rank untrusted entries lower at retrieval [[write-provenance-gate]]. One preregistered finding limits the quarantine part: once trust labels were shown, quarantining flagged writes cut no measurable attack success, while removing the labels raised it [[trust-labels-outweighed-quarantine]]. No finding supports the gate as a whole; it rests on techniques, such as capping agent writes per session [[cap-agent-memory-writes-per-session]].

### What form to store it in

Anything derived, such as a note, summary or view, points back to its origin and never replaces it, so it can be checked and corrected later, not only when written [[derived-knowledge-checkable-against-origin]]. On four long transcripts, a lean compaction plus one search into the archived history recalled 68.3%, against 45.8% for a larger summary [[compaction-recovery-beat-larger-summary]]. In retrieval, return the raw text. Summaries and extracted facts lose information, so they serve only as extra keys that lead back to it [[raw-value-summary-key]]. With one strong model on one 419-turn conversation, coding agents searching the raw history file scored 97-99%, against 87-95% for memory stores and BM25 and 95% for full context [[agents-on-raw-history-beat-memory-stores]]; most of one agent's lead came from photo captions the others lacked [[agent-search-lead-was-photo-captions]]. Six findings limit the idea (Tensions).

A writer building new notes reads the raw records, not its own earlier summaries; summarising summaries compounds their errors [[derive-from-raw-not-prior-summaries]]. Neutralizing false approvals in self-written summaries cut a successor's unauthorized actions from 24 to 7 of 120 runs; full history gave 0 [[false-approval-in-summary-drove-actions]].

Change the store by appending. New facts are added and linked to old ones; old entries are marked invalid or removed whole, never edited in place. Repeated model rewriting loses value even when fed perfect input [[append-only-memory]]. One mixed finding limits the rewriting clause to weaker backbones (Tensions).

A durable record of agent runs stores pointers to what it supersedes and bounded excerpts of tool output, never repeated snapshots or raw output; otherwise it grows without limit, and compression cuts disk, not writes [[bound-durable-records]]. With pointer-based compaction, 3,233 local session files had a median of 331 KB [[pointer-compaction-kept-logs-small]].

Keep long-term memory in a store no single harness owns, such as plain files with a rebuildable index [[memory-store-outlives-the-harness]]. One finding supports it: one store served three harnesses in all nine writer-reader pairs [[one-memory-store-shared-across-three-hosts]].

### How to recall it

First pick the schedule. Memory can act never, once at task start, on a trigger, on the agent's request, or every step; short- and long-term memory are just different schedules [[memory-timing-schedule]]. An always-on block restated 88% of its deliveries and raised cost 293% [[always-on-memory-restated]]. One trigger keys stored lessons to the kind of step the agent is on, such as reproduce or verify, rather than whole-task similarity [[retrieve-by-current-step]]. Four findings support it, such as +3.9 for a step-keyed memory in one ablation [[subtask-memory-ablation]]; one limits it: memory that starts empty trailed no memory early [[online-memory-trails-early]]. Restatement is a schedule too: one mid-run restatement raised adherence 5.6 points and more added nothing [[one-restatement-helps-more-do-not]]; elsewhere, restatement checkpoints cut violations for two models of four [[restatement-and-monitor-barely-help]].

Then rank by several signals at once (keyword match, embedding similarity, shared entities), since each misses what the others catch [[hybrid-retrieval]]. Twelve findings back it; fusing an embedding retriever's and a repository map's ranks raised Recall@20 from 0.707 to 0.733 [[fused-semantic-and-structural-ranks]]. Two limit it and one is mixed (Tensions).

How the agent runs retrieval, writing its own queries and searching until it can answer, can matter more than the store behind it; compare designs with plain search by the same agent [[agent-search-over-memory-backend]]. Over one experience-card store, agent search beat one-shot retrieval by 1-3 points on all three tested models [[agentic-card-search-beat-one-shot-rag]]. With a weak model, agents searching the raw history file fell to 28-29%, mostly answering without opening it [[weak-model-agents-skipped-the-file]].

### How to keep it current

A stored memory is valid for a query only if it is current, true and applies to the query's condition. Newest-wins is right only for real updates; a later false claim must not overwrite a fact, and conditional values coexist [[memory-fit-for-use]]. Auto-closing old facts by a text cue made 3 of 3 closures wrong [[auto-closed-facts-wrong]].

Agents do not reliably let a newer fact override an older one, even with both in view, and least when the change is only implied. Stale memory can do worse than none, so retire it before exposure [[drop-stale-before-exposure]]. A memory that adds new facts beside old ones scored 93.6 on knowledge updates against about 98 on its own single-session recall; the vendor blames older similar facts still surfacing [[add-only-memory-lowest-on-updates]]. One finding limits the idea and one is mixed (Tensions).

A change or deletion can invalidate what depends on it; a deleted fact survives in summaries built from it. Record dependencies, and mark dependents stale, or unknown when nothing replaces them [[propagate-invalidation]].

### When to retire and how to clean up

Later outcomes settle each bet: retire notes whose use leads to bad results [[note-is-a-bet]]. One finding limits pruning (Tensions).

Score a cleanup on both sides: the bad entry no longer acts as guidance, and every required good entry survives. Wiping the store passes a removal check, and collateral deletion is the common failure [[selective-repair]].

### How failures and successes become lessons

Organize successful runs into a few reusable lessons, such as routines with placeholders or a verified tool, and test them against the raw runs they came from; raw sometimes wins [[induce-routines-from-successes]]. Eight findings are against it. Lessons from failed runs helped one memory and hurt another [[failure-lessons-mixed]].

When writing a lesson from a correction, state the class behind it, not the case; memory that appends each correction as an exception passes practice but fails unseen siblings [[lesson-states-the-class-not-the-case]]. Final memory states held the revealed case in 75-98% of runs and the class name in at most 3% [[memory-kept-the-case-not-the-class]]. Scale a lesson to its independent support: one case earns a note, and only independent cases across tasks earn a shared rule. Replays and clones of one setup are repeated trials [[lesson-reach-needs-independent-cases]].

## Tensions and open questions

- **Raw against distilled.** [[raw-value-summary-key]] has six findings against it. Distilled lessons beat raw trajectories on one coding benchmark, in one run per cell with memory built on the test tasks [[distilled-lessons-beat-raw-trajectories]]. Experiential memory beat raw history on another benchmark, and that paper concludes the effect depends on the domain [[experiential-memory-beat-raw-on-tau2]]. Curated experience cards beat raw fix records for a coding agent [[governed-cards-beat-raw-fix-records]]. Yet distilled lessons fell below no memory with a 4B model [[distilled-lessons-below-no-memory]]. A verbatim example memory fell from 66% to 46% as shortcut wins accumulated (p=.048), while abstracted memory's rise was not significant [[verbatim-memory-kept-shortcuts]]. Agents used 69% of identifiers in a phased memory document against 27% in a raw trajectory [[memory-uptake-by-form]]. One study found storing both general and concrete forms did best [[abstract-over-concrete-memory]]. Which conditions favour which is not settled.
- **Memory against raw history.** [[memory-must-beat-raw-history]] has one finding against and two mixed. On recommending questions, truncated full context beat memory agents with one model but fell below one of them with another [[full-context-beat-memory-agents-on-recommending]]. Where memory starts to pay, by window size or by number of questions, is not measured beyond single studies.
- **Append-only against retire-before-exposure.** [[append-only-memory]] and [[drop-stale-before-exposure]] are marked as contrasting. Append-only already allows marking an entry invalid; the sharper clash is with a technique that edits a fact in its one place [[one-place-per-fact-edit-stale]]. The store does not say how the two combine.
- **Consolidation cuts both ways.** Consolidation lost tasks a model had already solved [[consolidation-lost-solved-tasks]], but consolidating an appendix past 20 notes recovered regressions [[consolidating-appendix-recovered]]. When consolidation is safe under [[append-only-memory]] is open.
- **Rewriting collapse may depend on the model.** A second pass collapsed a rewritten cheatsheet on a weak backbone, while with a stronger backbone it held, so the finding both supports and limits [[append-only-memory]] [[second-pass-collapsed-weak-backbone-memory]].
- **Pruning against keeping.** [[note-is-a-bet]] says to retire notes whose use leads to bad results. In one ablation, lessons with add plus delete scored 64.0, below append-only lessons written without seeing the store (70.0) and raw trajectories (76.6), though above append-only with the store visible (50.0) [[pruning-trailed-unpruned-memory]]. A playbook grown by merged deltas, never pruned, beat a prompt optimizer on two benchmarks [[playbook-beat-prompt-optimizer]]. When retiring helps more than it costs is open.
- **Checking hand notes is noisy.** A path scan of instruction files flagged many lines reviewers did not confirm as stale [[path-scan-for-stale-lines-noisy]], limiting [[hand-notes-hold-what-rarely-changes]].
- **Stale facts can sometimes be handled in place.** One sentence telling agents to follow the code when docs disagree moved 91.4% of choices to the code [[code-wins-sentence-fixed-stale-docs]]. Removing a stale line rather than correcting it cut dead-path use but not to zero; agents guessed the old folder from the layout, a mixed finding [[removed-line-left-agents-guessing]].
- **Hybrid retrieval is not always worth it.** Keyword search matched embeddings once raw text was indexed [[keyword-matched-embeddings-once-raw-indexed]], a local hybrid stack cost about 10-16 s per query [[hybrid-stack-latency]], and an embedding rerank lifted plain-text search but added nothing to structural search, a mixed finding [[structural-search-left-rerank-nothing]].
- **Agent search depends on the reader, and the backend still sets cost.** With a weak model, agents skipped the raw history file [[weak-model-agents-skipped-the-file]]. With the same agent, adding an indexed search backend cut tokens 39% at equal localization F1 (0.40), a mixed finding in one vendor-run study: the backend mattered for cost, not accuracy [[semantic-search-tool-cut-tokens-same-f1]].
- **Restating has a ceiling.** For [[memory-timing-schedule]], restatement checkpoints and a per-turn warning monitor left violations nearly unchanged for some models [[restatement-and-monitor-barely-help]]; how often to restate is not settled.
- **Provenance gates.** [[write-provenance-gate]] has no supporting finding. Its one finding suggests that showing trust labels does the work, while quarantine adds nothing measurable [[trust-labels-outweighed-quarantine]].
- **Durable records still grew.** An agent-kept prose ledger grew from 53 KB to 93 KB in one week after compaction [[agent-kept-ledger-grew-fast]], against [[bound-durable-records]].
- **Origin links have costs.** Keeping authorship in git notes needed about 460 lines of rules and still lost a note [[git-notes-attribution-loses-records]], and grounding summary claims by plain presence demoted most legitimate paraphrases [[presence-grounding-flags-paraphrase]].
- **Stronger models may not need the lesson.** A stronger model learned the hidden rule from feedback alone, and the added lesson gave 3-5 points [[stronger-model-learned-from-feedback-alone]].
- **Framework comparisons.** The one finding filed against [[memory-index-retrieve-read]], 473 items double-citing one re-studied source [[restudies-double-cited-473-items]], is about source counting; the store does not say how it limits the framework.
- **Thin evidence.** [[memory-store-outlives-the-harness]] and [[lesson-reach-needs-independent-cases]] rest on one finding each. [[share-memory-as-widely-as-users-expect]] (share memory as widely as users expect it to carry), [[one-hypothesis-per-quantity]], [[capture-now-organize-later]] and [[incremental-index-work-bounded-by-new-content]] have no findings.
- **Open.** How a write-time gate combines with cheap capture is not settled. For notes, the store has no measured rule for when use counts as a bad outcome. How wide sharing should be has no evidence.

## Where our projects stand

**second-brain.** Provenance is met: only the owner writes sign-off state, and only accepted proposals change signed text (concept-atlas, signoff-protection). Derived sheets link to source notes (concept-atlas), and quote-check keeps raw source words beside each decision. Resolvers only file items and merging is a later pass; each item is resolved against the store at write time (ingest-agent). Study agents read the cloned repo, not older notes (repo-study). Generated hub lists keep hand notes to what rarely changes. Caps never force rewriting another source's line, and govcheck scores the keep side of a cleanup. Gaps: resolvers start from extractor files, which are summaries (ingest-agent). Uncounted overflow lines grow without limit (caps-and-fitcap). Implementations and Sources lines are not protected from edits (store-lint). Search is keyword only (index-and-find). Writes are gated by kind, not expected use, and independent-source counting is advisory (three-kinds-of-item, consolidation). No later outcome retires an idea: consolidation retires ideas to evidence by kind and support, not by use, and a re-read offers only re-sign or a proposal, with no retire state (three-kinds-of-item, consolidation, reread-on-counter-evidence). Sign-offs are pulled once per round, and a failed pull runs on the old copy (signoff-protection). Invalidation warns or moves links but marks nothing stale (signoff-protection, reread-on-counter-evidence, consolidation). Code proves an excerpt exists, not that it supports the claim (repo-study), and research notes are never checked against the original (quote-check). Case-specific wording is caught only by the verifier (two-layer-separation).

**nana-pi.** Setup retires only legacy files whose captured fingerprints match, leaving user-edited files (setup-and-doctor). Ledgers are one JSON line per event under size caps, and the audit log rotates (lane-records). readme-check holds stated commands and paths against the repository, and the code map is generated (requirements-trace-rail). The pack lists no gaps for it on this theme.

## History
- 2026-11-18 t1: written from the pack
- 2026-11-18 t2: revised after verification (review/themes/agent-memory-verify.jsonl)
- 2026-11-18 t3: second-check fixes (review/themes/agent-memory-recheck.jsonl)
- 2026-11-18 t4: support cited for signed ideas shown only through limits
- 2026-11-19 t2: refreshed after b167-b170 (new decision for memory-must-beat-raw-history; mixed findings marked on append-only, drop-stale and hybrid retrieval; new limits on agent search, recall schedule and note retirement; learned-context finding count corrected)
- 2026-11-19 t2b: 7 fixes from the independent check
