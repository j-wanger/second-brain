---
name: Agent memory
status: proposed
---
Design memory for what the product carries forward; add machinery for a needed capability or a meaningful quality, cost or speed gain. Treat every note as a bet: write few, only what the record cannot show, only from trusted sources. Raw records stay the authority; summaries serve as keys. Change the store by appending and marking entries invalid. Retire stale facts before an agent sees them, and propagate the change. Guard provenance, invalidation and cleanup hardest; retrieval tuning is cheap.

## Strategy

Any memory design is a set of choices on five operations: form, evolve, retrieve, read and govern [[memory-index-retrieve-read]]. The decisions below take them in a builder's order. Context engineering owns what enters the window; this theme owns the durable store and the recall candidates it offers. A lesson with independent support goes on to improving the harness. Evaluation owns how a store is measured over time: updates, eviction and stale use.

### 1. What memory must enable, and the simplest adequate design
**Default:** State what the product must carry across sessions or projects; where existing records meet it, no additional system is required. Add a summary, index, digest or store where it delivers a needed capability or a meaningful gain in quality, total cost or response time over feasible simpler alternatives, keeping required quality, traceability and boundaries; full permitted history and simple search are feasible candidate baselines, not loading rules; one call's contents are context engineering's. Where cost decides, price the build by its break-even uses [[price-build-with-break-even]].
**Why:** In recall over conversation history, raw history usually matched or beat memory on accuracy while it fit [[memory-must-beat-raw-history]], and one build paid back only after hundreds of questions [[memory-build-pays-back-late]]; precomputed knowledge helped in some code and documentation settings, with stated limits [[precompute-before-the-question]]. General cross-project benefit is unproved.
**Changes when:** History outgrows the window: memory agents beat full context truncated to a budget on weekly recall [[memory-agents-beat-truncated-full-context]], though the gain depends on the task [[full-context-beat-memory-agents-on-recommending]]. A strong retriever can beat full context even when it fits [[rag-ties-full-context]].

### 2. What to write
**Default:** Write few notes, each a bet that it will be useful later [[note-is-a-bet]], and skip material unlikely to be needed again for this user [[gate-writes-by-expected-lifespan]]. Where a full record exists, rebuild views from it and note only what it cannot show, such as rejected alternatives [[note-what-the-record-lacks]]. A hand-written note keeps what rarely changes: the coarse map, boundaries, invariants; fast detail is generated from the record or checked against it [[hand-notes-hold-what-rarely-changes]]. Factual notes admit only claims the environment can confirm [[learned-context-states-facts-not-advice]]; advice on how to behave is steering, which goes through improving the harness's acceptance step, not into memory (map); routines go by decision 7. Capture cheaply while working and organize in a later pass [[capture-now-organize-later]]. Record what is not yet known as one hypothesis per quantity, so a verdict on one leaves the rest standing [[one-hypothesis-per-quantity]] (unmeasured).
**Why:** An append-everything memory degraded with use and collapsed under irrelevant experience, while one that rejected unrelated content at write time held [[write-curation-resisted-flood]]. Agent-written memory files held nothing without a better home [[auto-memory-mostly-had-better-homes]]. Injected rules mattered only when the repository could not reveal them [[pack-effect-needs-non-inferable-rules]].
**Changes when:** More notes keep paying: a playbook that kept accumulating bullets beat a concise optimized prompt [[playbook-beat-prompt-optimizer]]. The signed statement also warns that a gate guessing poorly does worse than storing everything; nothing has measured that yet.

### 3. Who may write, and where the store lives
**Default:** Record each entry's origin. Accept writes only from trusted sources, such as the owner or graded outcomes; keep untrusted text out of compaction summaries; rank untrusted entries lower at retrieval [[write-provenance-gate]]. Keep the store in plain files with a rebuildable index that no single harness owns [[memory-store-outlives-the-harness]], shared as widely as users expect it to carry, each session keeping its own workspace [[share-memory-as-widely-as-users-expect]] (unmeasured; the sharing scope is open). Agent boundaries owns what may change the agent's own steering.
**Why:** A poisoned write to reloaded state acts later, away from the moment that caused it [[agent-writable-state-is-attack-surface]]. A false approval in a self-written summary drove a successor's unauthorized actions [[false-approval-in-summary-drove-actions]].
**Changes when:** Trust labels are shown when entries are read: in one test, quarantining flagged writes then added nothing measurable, while removing the labels raised attack success [[trust-labels-outweighed-quarantine]]. Keep the labels in every case; whether they can stand in for the trusted-write rule is open, and until then the rule stays.

### 4. What form to store it in
**Default:** The raw record is the authority. Anything derived points back to its origin and never replaces it [[derived-knowledge-checkable-against-origin]]. Retrieval returns raw text; summaries and extracted facts serve only as extra keys [[raw-value-summary-key]]. New notes are built from raw records, not earlier summaries [[derive-from-raw-not-prior-summaries]]. Change the store by appending: link new facts to old ones and mark old entries invalid or remove them whole, never editing in place [[append-only-memory]]. Run records keep pointers and bounded excerpts, not repeated snapshots [[bound-durable-records]]; an index over growing history updates from new content and a bounded tail [[incremental-index-work-bounded-by-new-content]] (unmeasured).
**Why:** Summaries lose information and summaries of summaries compound errors. Agents searching a raw history file outscored memory stores on one long conversation [[agents-on-raw-history-beat-memory-stores]]; a lean compaction plus one search into the archive recalled more than a larger summary [[compaction-recovery-beat-larger-summary]]. Repeated consolidation lost tasks a model had already solved [[consolidation-lost-solved-tasks]].
**Changes when:** The domain favours distilled form: experiential memory beat raw history on one benchmark, and its authors conclude the effect depends on the domain [[experiential-memory-beat-raw-on-tau2]]. Even then, keep the raw record as source and test the distilled form against it.

### 5. How to recall it
**Default:** Choose the recall schedule on its own [[memory-timing-schedule]]. Start with task recall at start plus search on the agent's request: in one test an always-on block mostly restated itself at much higher cost [[always-on-memory-restated]]. Rank by several signals at once (keyword, embedding, shared entities) [[hybrid-retrieval]]; fusing two rankers raised recall [[fused-semantic-and-structural-ranks]]. Let the agent write its own queries and search until it can answer, and compare any backend with plain search by the same agent [[agent-search-over-memory-backend]].
**Why:** Each signal misses what the others catch. Agent search beat one-shot retrieval over the same store [[agentic-card-search-beat-one-shot-rag]].
**Changes when:** Constraints must hold over a long run: re-delivering them at checkpoints helped some models [[restatement-and-monitor-barely-help]]. Raw text is indexed and latency counts: keyword-only search then matched embeddings at a fraction of the latency [[keyword-matched-embeddings-once-raw-indexed]].

### 6. How to keep it current and clean it up
**Default:** A memory is valid for a query only if it is current, true and applies to the query's condition; newest wins only for real updates, and conditional values coexist [[memory-fit-for-use]]. Retire stale entries before an agent sees them [[drop-stale-before-exposure]]. Record dependencies, and mark dependents stale, or unknown when nothing replaces them [[propagate-invalidation]]. Retire notes whose use leads to bad results [[note-is-a-bet]]. Score every cleanup on both sides: the bad entry stops guiding, and every required good entry survives [[selective-repair]].
**Why:** Agents do not reliably let a newer fact override an older one. A memory that kept older similar facts beside new ones scored lowest on updates [[add-only-memory-lowest-on-updates]]; closing old facts by a text cue was wrong every time [[auto-closed-facts-wrong]]. Collateral deletion is the common cleanup failure.
**Changes when:** The stale text is an instruction file that the code contradicts: one sentence telling agents to follow the code moved most choices to the code, stale file still in place [[code-wins-sentence-fixed-stale-docs]].

### 7. How runs become lessons
**Default:** Organize successful runs into a few reusable routines or verified tools, and test them against the raw runs they came from [[induce-routines-from-successes]]. A lesson from a correction states the class, not the case [[lesson-states-the-class-not-the-case]]. One case earns a note; only independent cases across tasks earn a shared rule [[lesson-reach-needs-independent-cases]].
**Why:** Memory kept the revealed case and almost never the class name [[memory-kept-the-case-not-the-class]], so it passes practice and fails unseen siblings. Organized lessons can pay well: a self-curated cheatsheet lifted several tasks sharply [[curated-cheatsheet-raised-accuracy]].
**Changes when:** The model is small: distilled lessons fell below no memory with a 4B model [[distilled-lessons-below-no-memory]].

## Where being wrong costs most
Ranked by cost:
1. **Untrusted or false writes (decision 3).** Silent and delayed: the write steers later runs [[agent-writable-state-is-attack-surface]], and a false approval in a summary drove unauthorized actions [[false-approval-in-summary-drove-actions]]. Spend provenance checks and human review here.
2. **Stale facts and unpropagated invalidation (decision 6).** Silent: after a schema drift, stored lessons scored zero [[stream-memory-helped-but-went-stale]], and a deleted fact survives in summaries built from it [[propagate-invalidation]].
3. **Destructive change: rewriting in place, consolidation, cleanup (decisions 4, 6).** Irreversible once the origin is gone: consolidation lost solved tasks [[consolidation-lost-solved-tasks]], and cleanups delete good entries [[selective-repair]]. Appending and keeping raw records keep it reversible.
4. **Case-shaped lessons (decision 7).** Silent until a sibling case arrives [[lesson-states-the-class-not-the-case]].
5. **Adding memory machinery (decision 1).** Expensive but reversible: the build can cost more than the raw alternative and pay back only after many uses [[memory-build-pays-back-late]]; where it is justified by cost savings, price it with its break-even before committing [[price-build-with-break-even]], and count full lifecycle cost either way.
6. **Cheap and reversible:** what to write while the raw record stays, the recall schedule and ranking. Default, check against raw history on task outcomes, move on.

## What to try next
1. **Warning-only invalidation against retire-and-propagate,** across a stream of updates and deletions. One arm only warns on a changed fact; the other retires stale entries before exposure and marks dependents stale. Score both sides: stale entries that still steer, and required good entries lost [[selective-repair]]. If warning matches on both, it becomes an accepted alternative to retirement; if not, retirement and propagation are required. Settles [[drop-stale-before-exposure]] and [[propagate-invalidation]] against an in-place warning [[code-wins-sentence-fixed-stale-docs]]; evaluation owns the measurement design.
2. **Raw against distilled, same reader, per domain.** A domain where distilled form wins on unseen tasks gets distilled values, raw kept as source. Settles when [[raw-value-summary-key]] yields to distilled form ([[distilled-lessons-beat-raw-trajectories]] against [[agents-on-raw-history-beat-memory-stores]]).
3. **Memory against raw history as history grows,** priced with break-even. The crossover length becomes a candidate threshold for that recall task and design only. Finds where added machinery beats the simpler adequate design for recall over a growing history [[memory-must-beat-raw-history]].
4. **One lesson admitted two ways,** as a memory note and through the improvement acceptance step, scored on unseen siblings. If the paths score alike, one admission rule serves both. Settles whether factual memory and learned steering need separate admission rules [[lesson-states-the-class-not-the-case]] [[learned-context-states-facts-not-advice]].
5. **Retire by outcome against never prune,** on one task stream. If never pruning wins, retirement waits for a measured bad-outcome rule. Settles the retire clause of [[note-is-a-bet]], which [[pruning-trailed-unpruned-memory]] contests.

## Tensions and open questions
- **Raw against distilled:** distilled memory won in some studies [[governed-cards-beat-raw-fix-records]]; verbatim memory kept shortcuts [[verbatim-memory-kept-shortcuts]]; storing both forms did best once [[abstract-over-concrete-memory]].
- **Write-time gate against cheap capture:** how they combine is not settled.
- **Trust labels against the write gate:** whether labels shown at read time can replace it [[trust-labels-outweighed-quarantine]].
- **Append-only against rewriting:** a technique edits a stale fact in its one place [[one-place-per-fact-edit-stale]]; consolidation recovered regressions past a size [[consolidating-appendix-recovered]]; rewriting collapse may depend on the model [[second-pass-collapsed-weak-backbone-memory]].
- **Recall depends on the reader and the store:** weak models skipped the file [[weak-model-agents-skipped-the-file]]; the backend still set cost [[semantic-search-tool-cut-tokens-same-f1]]; memory that starts empty trailed no memory until it filled [[online-memory-trails-early]].
- **Bounded records still grew** when agents kept prose ledgers [[agent-kept-ledger-grew-fast]], though pointer-based compaction kept session logs small [[pointer-compaction-kept-logs-small]]; origin links have costs [[git-notes-attribution-loses-records]] [[presence-grounding-flags-paraphrase]].
- **Stronger models may not need the lesson** [[stronger-model-learned-from-feedback-alone]].
- **Checking hand notes is noisy** [[path-scan-for-stale-lines-noisy]], yet stale specs were the main failure over one codebase's long use [[codified-context-usage-and-upkeep]].
- **Open:** when use counts as a bad outcome for retiring a note; how wide sharing should be and how sessions are isolated.

## Where our projects stand
**second-brain.** Meets provenance (only the owner writes sign-off state; only accepted proposals change signed text), origin links (sheets link to source notes; raw source words kept beside each decision), capture-then-organize (resolvers file; merging is a later pass), deriving from raw (study agents read the cloned repo), generated lists over hand notes, appending under caps, and two-sided cleanup scoring. Gaps: resolvers start from extractor summaries; uncounted overflow lines grow without limit; Implementations and Sources lines are not protected from edits; search is keyword only; writes are gated by kind, not expected use, and independent-source counting is advisory; no later outcome retires an idea; sign-offs are pulled once per round; invalidation warns but marks nothing stale; research notes are never checked against the original.

**nana-pi.** Setup retires only files whose captured fingerprints match, leaving user-edited ones; ledgers are one JSON line per event under size caps; stated commands and paths are held against the repository, and the code map is generated. The pack lists no gaps on this theme.

## History
- 2026-11-18 t1: written from the pack
- 2026-11-18 t2: revised after verification (review/themes/agent-memory-verify.jsonl)
- 2026-11-18 t3: second-check fixes (review/themes/agent-memory-recheck.jsonl)
- 2026-11-18 t4: support cited for signed ideas shown only through limits
- 2026-11-19 t2: refreshed after b167-b170 (new decision for memory-must-beat-raw-history; mixed findings marked on append-only, drop-stale and hybrid retrieval; new limits on agent search, recall schedule and note retirement; learned-context finding count corrected)
- 2026-11-19 t2b: 7 fixes from the independent check
- 2026-11-19 t3: rewritten to the v3 format (strategy, cost of error, trials; counts removed)
- 2026-11-19 t3b: fixes from the accuracy check and the outside fit review
- 2026-11-18 p: signed off in the Atlas
- 2026-11-26: opening sentence, Strategy section 1 and its two references (risk item 5, trial 3) reframed under the owner's walkthrough answer on agent-memory/1 (sources/owner/2026-11-26-walkthrough-agent-memory-1-purpose-and-design.md); the rest unchanged. Status back to proposed until the Agent memory theme closeout records the new text; the 2026-11-22 signed record is preserved (review/themes/agent-memory-theme-delta-2026-11-26.md).
