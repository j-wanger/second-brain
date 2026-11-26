# Agent memory theme: framing changes of 2026-11-26

Source: sources/owner/2026-11-26-walkthrough-agent-memory-1-purpose-and-design.md (owner answer "Agree with this principle and framing", which authorizes replacing the raw-history-first rule in decision 1 and the matching theme framing, preserving the previous signed record as history).
Also: sources/owner/2026-11-26-walkthrough-agent-memory-2-source-trust.md (owner answer "Agree with these refinements" on decision 2), for the opening clause on sources, Strategy section 3's trust rule and Changes when, and the matching tension line.
Also: sources/owner/2026-11-26-walkthrough-agent-memory-3-what-to-keep.md (owner answer "Agree with these refinements" on decision 3), for the opening clause on what to keep and Strategy section 2's selection rules.
Also: sources/owner/2026-11-26-walkthrough-agent-memory-4-evidence-and-use.md (owner answer "Agree with these refinements" on decision 4), for the opening clause on records, Strategy section 4's form and authority clauses, and Strategy section 3's storage clause.
Also: sources/owner/2026-11-26-walkthrough-agent-memory-5-updating.md (owner answer "Agreed" on decision 5, after "Walk me through it" and the reviewer's explanation), for the opening clause on change, Strategy section 4's change clause, section 6's currency clauses and risk item 3's title and reversibility line.
Also: sources/owner/2026-11-26-walkthrough-agent-memory-6-role-based-recall.md (owner answer "Agreed" on decision 6, with the refinement to separate by type of work or role), for Strategy section 5's recall Default and Why and section 3's sharing clause.
Also: sources/owner/2026-11-26-walkthrough-agent-memory-7-lessons.md (owner answer "Yes" on decision 7), for Strategy section 7's lesson Default and Why.
Also: sources/owner/2026-11-26-walkthrough-agent-memory-8-retirement.md (owner answer "Agreed" on decision 8), for Strategy section 6's retirement clauses; and a cumulative reconciliation of existing lines with the eight approved decisions, identified in the reviewer's cumulative read (the Strategy intro on lessons, risk items 1 and 6 and their section labels, trials 1, 4 and 5, the open question on retirement, and a dated historical label on Where our projects stand). No new policy choice is introduced.

## The previous signed record (preserved, unchanged)
- consumption/agreed.json key theme:agent-memory, state agreed, at 2026-11-22T00:45:22.467Z; statement SHA-256 c2172fe14dd3ec8f76c816dbeb2016bddfa89f2ae262a2d77e76f7438106da77, equal byte for byte to the theme body before this change.
- Live copy: review/atlas-pulls/2026-11-26-1/state/theme:agent-memory.json. Neither is edited, and no live acceptance is created.

## What changed in themes/agent-memory.md
Only the lines below; every other line of the reading is unchanged. Status goes back to proposed, as ./sb batch pull sets it for text that differs from the signed record, until the Agent memory theme closeout records the new text under the walkthrough recording authorization. ./sb propose is not used: it is not a full-theme path.

- Before:

      status: agreed

  After:

      status: proposed

- Before:

      Build memory only where it beats sending the raw history to the same reader. Treat every note as a bet: write few, only what the record cannot show, only from trusted sources. Raw records stay the authority; summaries serve as keys. Change the store by appending and marking entries invalid. Retire stale facts before an agent sees them, and propagate the change. Guard provenance, invalidation and cleanup hardest; retrieval tuning is cheap.

  After:

      Design memory for what the product carries forward; add machinery for a needed capability or a meaningful quality, cost or speed gain. Treat every note as a bet: keep what has a plausible future use, sourced. Originals stay the record; summaries stay traceable to them. Change memory with recoverable history; keep superseded facts out of current work, and propagate the change. Guard provenance, invalidation and cleanup hardest; retrieval tuning is cheap.

- Before:

      Any memory design is a set of choices on five operations: form, evolve, retrieve, read and govern [[memory-index-retrieve-read]]. The decisions below take them in a builder's order. Context engineering owns what enters the window; this theme owns the durable store and the recall candidates it offers. A lesson with independent support goes on to improving the harness. Evaluation owns how a store is measured over time: updates, eviction and stale use.

  After:

      Any memory design is a set of choices on five operations: form, evolve, retrieve, read and govern [[memory-index-retrieve-read]]. The decisions below take them in a builder's order. Context engineering owns what enters the window; this theme owns the durable store and the recall candidates it offers. Lessons reach improving the harness as candidates; decision 7 governs activation. Evaluation owns how a store is measured over time: updates, eviction and stale use.

- Before:

      ### 1. Whether to build memory
      **Default:** While the history fits the window, send it whole by default; build a store only if it beats that on the same reader [[memory-must-beat-raw-history]]. Beyond the window, or where cost decides, price the build with its break-even number of uses [[price-build-with-break-even]].
      **Why:** While history fits, raw history usually matches or beats memory on accuracy. One memory build cost more than a whole full-context rollout and paid back only after hundreds of questions [[memory-build-pays-back-late]].

  After:

      ### 1. What memory must enable, and the simplest adequate design
      **Default:** State what the product must carry across sessions or projects; where existing records meet it, no additional system is required. Add a summary, index, digest or store where it delivers a needed capability or a meaningful gain in quality, total cost or response time over feasible simpler alternatives, keeping required quality, traceability and boundaries; full permitted history and simple search are feasible candidate baselines, not loading rules; one call's contents are context engineering's. Where cost decides, price the build by its break-even uses [[price-build-with-break-even]].
      **Why:** In recall over conversation history, raw history usually matched or beat memory on accuracy while it fit [[memory-must-beat-raw-history]], and one build paid back only after hundreds of questions [[memory-build-pays-back-late]]; precomputed knowledge helped in some code and documentation settings, with stated limits [[precompute-before-the-question]]. General cross-project benefit is unproved.

- Before:

      **Default:** Write few notes, each a bet that it will be useful later [[note-is-a-bet]], and skip material unlikely to be needed again for this user [[gate-writes-by-expected-lifespan]]. Where a full record exists, rebuild views from it and note only what it cannot show, such as rejected alternatives [[note-what-the-record-lacks]]. A hand-written note keeps what rarely changes: the coarse map, boundaries, invariants; fast detail is generated from the record or checked against it [[hand-notes-hold-what-rarely-changes]]. Factual notes admit only claims the environment can confirm [[learned-context-states-facts-not-advice]]; advice on how to behave is steering, which goes through improving the harness's acceptance step, not into memory (map); routines go by decision 7. Capture cheaply while working and organize in a later pass [[capture-now-organize-later]]. Record what is not yet known as one hypothesis per quantity, so a verdict on one leaves the rest standing [[one-hypothesis-per-quantity]] (unmeasured).

  After:

      **Default:** Keep what has a plausible use in future work, decisions, explanation or recovery, each note a bet [[note-is-a-bet]]: reusable knowledge, project context and resume state (an exact error, unfinished step), in the scope and lifetime its use needs [[gate-writes-by-expected-lifespan]]. Prefer a pointer or view of an existing record, or a source-linked copy or summary, model-written included, where it improves access, understanding or continuity, and keep rejected alternatives [[note-what-the-record-lacks]]. Derived detail stays traceable and current-checked; hand-written notes suit what rarely changes [[hand-notes-hold-what-rarely-changes]]. Notes keep source and status, hypotheses marked, one per quantity [[one-hypothesis-per-quantity]] (unmeasured); material promoted or loaded as authoritative behavioural instruction or control follows separate admission; attributed data informs authorized work [[learned-context-states-facts-not-advice]]; routines go by decision 7. Capture while details exist; organize when useful [[capture-now-organize-later]]. Judge selection on useful information lost and unnecessary or misleading information kept, not volume or format.

- Before:

      **Changes when:** More notes keep paying: a playbook that kept accumulating bullets beat a concise optimized prompt [[playbook-beat-prompt-optimizer]]. The signed statement also warns that a gate guessing poorly does worse than storing everything; nothing has measured that yet.

  After:

      **Changes when:** More notes keep paying: a playbook that kept accumulating bullets beat a concise optimized prompt [[playbook-beat-prompt-optimizer]]. The idea's warning that a poorly guessing gate does worse than storing everything is unmeasured.

- Before:

      **Default:** Record each entry's origin. Accept writes only from trusted sources, such as the owner or graded outcomes; keep untrusted text out of compaction summaries; rank untrusted entries lower at retrieval [[write-provenance-gate]]. Keep the store in plain files with a rebuildable index that no single harness owns [[memory-store-outlives-the-harness]], shared as widely as users expect it to carry, each session keeping its own workspace [[share-memory-as-widely-as-users-expect]] (unmeasured; the sharing scope is open). Agent boundaries owns what may change the agent's own steering.

  After:

      **Default:** Draw on any source within access boundaries; keep each entry's source, derivation and status (said, observed, checked, inferred, proposed) through summaries and handoffs, trust per claim and use [[write-provenance-gate]]. Recall or rewriting alone never adds verification, independence or approval; access and admission are enforced outside the model. Choose storage and portability by the product's needs [[memory-store-outlives-the-harness]], shared by intended use and authorized access, never leaking across users or consuming an unrelated session's handoff [[share-memory-as-widely-as-users-expect]] (unmeasured). Agent boundaries owns what may change the agent's own steering.

- Before:

      **Changes when:** Trust labels are shown when entries are read: in one test, quarantining flagged writes then added nothing measurable, while removing the labels raised attack success [[trust-labels-outweighed-quarantine]]. Keep the labels in every case; whether they can stand in for the trusted-write rule is open, and until then the rule stays.

  After:

      **Changes when:** Trust labels are shown when entries are read: in one test, quarantining flagged writes then added nothing measurable, while removing the labels raised attack success [[trust-labels-outweighed-quarantine]]. Labels help but never replace outside enforcement.

- Before:

      **Default:** The raw record is the authority. Anything derived points back to its origin and never replaces it [[derived-knowledge-checkable-against-origin]]. Retrieval returns raw text; summaries and extracted facts serve only as extra keys [[raw-value-summary-key]]. New notes are built from raw records, not earlier summaries [[derive-from-raw-not-prior-summaries]]. Change the store by appending: link new facts to old ones and mark old entries invalid or remove them whole, never editing in place [[append-only-memory]]. Run records keep pointers and bounded excerpts, not repeated snapshots [[bound-durable-records]]; an index over growing history updates from new content and a bounded tail [[incremental-index-work-bounded-by-new-content]] (unmeasured).
      **Why:** Summaries lose information and summaries of summaries compound errors. Agents searching a raw history file outscored memory stores on one long conversation [[agents-on-raw-history-beat-memory-stores]]; a lean compaction plus one search into the archive recalled more than a larger summary [[compaction-recovery-beat-larger-summary]]. Repeated consolidation lost tasks a model had already solved [[consolidation-lost-solved-tasks]].
      **Changes when:** The domain favours distilled form: experiential memory beat raw history on one benchmark, and its authors conclude the effect depends on the domain [[experiential-memory-beat-raw-on-tau2]]. Even then, keep the raw record as source and test the distilled form against it.

  After:

      **Default:** A source shows what was said or observed, not that it is true, current or an instruction; derived knowledge stays traceable to its source and version and never silently replaces it [[derived-knowledge-checkable-against-origin]]. Retrieval returns the form the task needs, checking exact wording and disputed details against the original [[raw-value-summary-key]]; summaries may be reused while trail and meaning survive [[derive-from-raw-not-prior-summaries]]. Change it by corrections, versioned edits or merges that keep the evidence and recoverable history [[append-only-memory]]. Shared material is stored once where practical and referenced, raw logs and needed snapshots allowed [[bound-durable-records]]; an index over growing history updates from new content and a bounded tail [[incremental-index-work-bounded-by-new-content]] (unmeasured).
      **Why:** Summaries can lose information: raw-history search beat memory stores on one conversation [[agents-on-raw-history-beat-memory-stores]], lean compaction plus archive search beat a larger summary [[compaction-recovery-beat-larger-summary]], and repeated consolidation lost solved tasks [[consolidation-lost-solved-tasks]].
      **Changes when:** The domain favours distilled form: experiential memory beat raw history on one benchmark, and its authors conclude the effect depends on the domain [[experiential-memory-beat-raw-on-tau2]]. Even then, keep the originals and test the distilled form against them.

- Before:

      **Default:** Choose the recall schedule on its own [[memory-timing-schedule]]. Start with task recall at start plus search on the agent's request: in one test an always-on block mostly restated itself at much higher cost [[always-on-memory-restated]]. Rank by several signals at once (keyword, embedding, shared entities) [[hybrid-retrieval]]; fusing two rankers raised recall [[fused-semantic-and-structural-ranks]]. Let the agent write its own queries and search until it can answer, and compare any backend with plain search by the same agent [[agent-search-over-memory-backend]].
      **Why:** Each signal misses what the others catch. Agent search beat one-shot retrieval over the same store [[agentic-card-search-beat-one-shot-rag]].

  After:

      **Default:** Fit delivery to the work and role [[memory-timing-schedule]]: planning draws on relevant goals, principles, rationale and experience, carrying what execution needs into the spec; spec-led execution uses the spec and live artifacts, with targeted recovery for relevant gaps or changes; review recovers intent to judge independently. Deliver at start, on change, at checkpoints or on request; an always-on block mostly restated itself at high cost once [[always-on-memory-restated]]. Use the simplest adequate search, measuring any combination [[hybrid-retrieval]] [[fused-semantic-and-structural-ranks]], with plain search one feasible comparison [[agent-search-over-memory-backend]].
      **Why:** Agent search beat one-shot retrieval over the same store [[agentic-card-search-beat-one-shot-rag]].

- Before:

      **Default:** A memory is valid for a query only if it is current, true and applies to the query's condition; newest wins only for real updates, and conditional values coexist [[memory-fit-for-use]]. Retire stale entries before an agent sees them [[drop-stale-before-exposure]]. Record dependencies, and mark dependents stale, or unknown when nothing replaces them [[propagate-invalidation]]. Retire notes whose use leads to bad results [[note-is-a-bet]]. Score every cleanup on both sides: the bad entry stops guiding, and every required good entry survives [[selective-repair]].

  After:

      **Default:** A claim is used as a current fact only if it is current, true and applies to the query's condition, while marked historical or contested data serves its purpose; newest wins only for real updates, and conditional values coexist [[memory-fit-for-use]]. Keep known invalid or superseded claims out of current work by default, retrievable as dated history [[drop-stale-before-exposure]]. Record dependencies, and mark dependents stale, or unknown when nothing replaces them [[propagate-invalidation]]. Retire wrong, superseded or expired notes from current use without awaiting harm [[note-is-a-bet]]; repair narrowly, checking that unwanted material stops guiding and required information survives [[selective-repair]].

- Before:

      **Default:** Organize successful runs into a few reusable routines or verified tools, and test them against the raw runs they came from [[induce-routines-from-successes]]. A lesson from a correction states the class, not the case [[lesson-states-the-class-not-the-case]]. One case earns a note; only independent cases across tasks earn a shared rule [[lesson-reach-needs-independent-cases]].
      **Why:** Memory kept the revealed case and almost never the class name [[memory-kept-the-case-not-the-class]], so it passes practice and fails unseen siblings. Organized lessons can pay well: a self-curated cheatsheet lifted several tasks sharply [[curated-cheatsheet-raised-accuracy]].

  After:

      **Default:** Keep the case, a candidate lesson, a supported claim and an active instruction distinct; one case stays useful as attributed, tentative data [[lesson-states-the-class-not-the-case]]. Organize runs into routines or tools where useful [[induce-routines-from-successes]]. A claim of transfer needs independent support, tested on new and non-applicable cases; activation needs agreed acceptance [[lesson-reach-needs-independent-cases]].
      **Why:** In one benchmark memory kept the revealed case, rarely the class [[memory-kept-the-case-not-the-class]], passing practice and failing unseen siblings. Lessons can pay: a self-curated cheatsheet, learned online over scored queries, lifted several tasks [[curated-cheatsheet-raised-accuracy]].

- Before:

      1. **Untrusted or false writes (decision 3).** Silent and delayed: the write steers later runs [[agent-writable-state-is-attack-surface]], and a false approval in a summary drove unauthorized actions [[false-approval-in-summary-drove-actions]]. Spend provenance checks and human review here.
      2. **Stale facts and unpropagated invalidation (decision 6).** Silent: after a schema drift, stored lessons scored zero [[stream-memory-helped-but-went-stale]], and a deleted fact survives in summaries built from it [[propagate-invalidation]].
      3. **Destructive change: rewriting in place, consolidation, cleanup (decisions 4, 6).** Irreversible once the origin is gone: consolidation lost solved tasks [[consolidation-lost-solved-tasks]], and cleanups delete good entries [[selective-repair]]. Appending and keeping raw records keep it reversible.
      4. **Case-shaped lessons (decision 7).** Silent until a sibling case arrives [[lesson-states-the-class-not-the-case]].
      5. **Building a store (decision 1).** Expensive but reversible: the build can cost more than the raw alternative and pay back only after many uses [[memory-build-pays-back-late]]; price it with its break-even before committing [[price-build-with-break-even]].
      6. **Cheap and reversible:** what to write while the raw record stays, the recall schedule and ranking. Default, check against raw history on task outcomes, move on.

  After:

      1. **Untrusted or false writes (section 3).** Silent and delayed: the write steers later runs [[agent-writable-state-is-attack-surface]], and a false approval in a summary drove unauthorized actions [[false-approval-in-summary-drove-actions]]. Spend the required provenance and admission controls, with proportionate review, here.
      2. **Stale facts and unpropagated invalidation (section 6).** Silent: after a schema drift, stored lessons scored zero [[stream-memory-helped-but-went-stale]], and a deleted fact survives in summaries built from it [[propagate-invalidation]].
      3. **Change that loses evidence or history: edits, consolidation, cleanup (sections 4, 6).** Irreversible once the origin is gone: consolidation lost solved tasks [[consolidation-lost-solved-tasks]], and cleanups delete good entries [[selective-repair]]. Recoverable history and kept originals keep it reversible.
      4. **Case-shaped lessons (section 7).** Silent until a sibling case arrives [[lesson-states-the-class-not-the-case]].
      5. **Adding memory machinery (section 1).** Expensive but reversible: the build can cost more than the raw alternative and pay back only after many uses [[memory-build-pays-back-late]]; where it is justified by cost savings, price it with its break-even before committing [[price-build-with-break-even]], and count full lifecycle cost either way.
      6. **Cheap and reversible:** what to write while the raw record stays, the recall schedule and ranking. Default, compare with raw history or another simpler alternative where useful, move on.

- Before:

      1. **Warning-only invalidation against retire-and-propagate,** across a stream of updates and deletions. One arm only warns on a changed fact; the other retires stale entries before exposure and marks dependents stale. Score both sides: stale entries that still steer, and required good entries lost [[selective-repair]]. If warning matches on both, it becomes an accepted alternative to retirement; if not, retirement and propagation are required. Settles [[drop-stale-before-exposure]] and [[propagate-invalidation]] against an in-place warning [[code-wins-sentence-fixed-stale-docs]]; evaluation owns the measurement design.

  After:

      1. **Warning-only invalidation against retire-and-propagate,** across a stream of updates and deletions. One arm only warns on a changed fact; the other retires stale entries before exposure and marks dependents stale. Score both sides: stale entries that still steer, and required good entries lost [[selective-repair]]. If warning matches on both, it may serve where decision 5 allows, never keeping known invalid claims as current facts; if not, retirement and propagation are required. Settles [[drop-stale-before-exposure]] and [[propagate-invalidation]] against an in-place warning [[code-wins-sentence-fixed-stale-docs]]; evaluation owns the measurement design.

- Before:

      3. **Memory against raw history as history grows,** priced with break-even. The crossover length becomes the build threshold. Finds where [[memory-must-beat-raw-history]] flips the default to building.
      4. **One lesson admitted two ways,** as a memory note and through the improvement acceptance step, scored on unseen siblings. If the paths score alike, one admission rule serves both. Settles whether factual memory and learned steering need separate admission rules [[lesson-states-the-class-not-the-case]] [[learned-context-states-facts-not-advice]].
      5. **Retire by outcome against never prune,** on one task stream. If never pruning wins, retirement waits for a measured bad-outcome rule. Settles the retire clause of [[note-is-a-bet]], which [[pruning-trailed-unpruned-memory]] contests.

  After:

      3. **Memory against raw history as history grows,** priced with break-even. The crossover length becomes a candidate threshold for that recall task and design only. Finds where added machinery beats the simpler adequate design for recall over a growing history [[memory-must-beat-raw-history]].
      4. **One lesson admitted two ways,** as a memory note and through the improvement acceptance step, scored on unseen siblings. Compare usefulness within each path; equal scores never merge factual admission with instruction authority. Tests the relative usefulness of each form while its own authority and admission rules remain [[lesson-states-the-class-not-the-case]] [[learned-context-states-facts-not-advice]].
      5. **Retire by outcome against never prune,** for otherwise valid entries of uncertain usefulness, on one task stream. If never pruning wins, prune less there; known false, superseded or expired material still leaves current use. Settles the retire clause of [[note-is-a-bet]], which [[pruning-trailed-unpruned-memory]] contests.

- Before:

      - **Trust labels against the write gate:** whether labels shown at read time can replace it [[trust-labels-outweighed-quarantine]].

  After:

      - **Trust labels against enforcement:** labels help, but decision 2 keeps the boundary outside the model [[trust-labels-outweighed-quarantine]].

- Before:

      - **Open:** when use counts as a bad outcome for retiring a note; how wide sharing should be and how sessions are isolated.

  After:

      - **Open:** how to judge usefulness when it is uncertain; how wide sharing should be and how sessions are isolated.

- Before:



  After:

      *Historical pack assessment (2026-11-19), not current runtime validation; a gap named here, such as starting from summaries or keyword-only search, is not by itself a failure under the revised decisions.*


## Related decision changes
- agent-memory/1 replaced per the same answer (question, principle, Default, Why, Changes when, check; audit open); its id and file name are unchanged.
- Cross-references reconciled minimally: context-engineering/1 and agent-memory/6 no longer defer raw-history loading to agent-memory/1, and agent-memory/6's not-applicable case no longer mentions raw history sent whole; neither decision's own policy is adopted or otherwise changed.
- agent-memory/2 replaced per its answer (principle, Default, Why, Changes when, check; audit open); its question title is kept because agent-boundaries/8's recorded statement cites it.
- agent-memory/3 replaced per its answer (principle, Default, Why, Changes when, check; audit open); question title kept, since other decisions cite it. agent-memory/2's selection reference no longer says "still pending".
- agent-memory/4 replaced per its answer (principle, Default, Why, Changes when, check; audit open); question title kept. context-engineering/5's memory-hit sentence and its check's two memory clauses aligned (audit open for that change only; its own policy not adopted).
- agent-memory/5 replaced per its answer (principle, Default, Why, Changes when, check; audit open); question title kept. agent-memory/4's updating reference no longer pending (retirement stays pending).
- agent-memory/6 replaced per its answer (principle, Default, Why, Changes when, check; audit open); question title kept. agent-memory/2's flagged preload conflict closed. context-engineering/1's every-turn content rule gained the memory exception for role- and task-appropriate delivery (principle, Default, check; audit open; its own policy not adopted).
- agent-memory/7 replaced per its answer (principle, Default, Why, Changes when, check; audit open); question title kept.
- agent-memory/8 replaced per its answer (principle, Default, Why, Changes when, check; audit open); question title kept. agent-memory/4 and /5 no longer call retirement pending.
- themes/map.md (proposed, unsigned): a dated memory note saying agent-memory decisions 1 to 8 govern its memory clauses, and three superseded memory clauses shortened or removed to fit its 900-word cap; the rest of the map, its status and the recorded map decisions unchanged.
