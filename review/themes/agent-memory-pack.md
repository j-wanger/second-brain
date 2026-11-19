# Pack for theme "Agent memory" (agent-memory)

Scope: see review/themes/theme-definitions.md. Ideas are grouped by their problem hub for context.

## Hub agent-changes-what-steers-it
Problem: When an agent can change state that later steers it (memory, files, its own schedule), one bad write or runaway loop keeps acting after the moment that caused it, with nothing outside to stop or undo it.

### selective-repair (SIGNED)
Statement: Score a cleanup on both sides: the bad entry no longer acts as guidance, and every required good entry survives. Wiping the store passes a removal check, and collateral deletion is the common failure.
Kind: principle; parent: None; also hubs: []
Relations: overlaps obligations-before-prohibitions; supports propagate-invalidation
Evidence: 19 findings for, 0 against, 0 mixed, 32 techniques; Implementations lines: 11
- for: [[agent-dead-code-pass-gate-caught-few]] An agent dead-code command found about 356 candidates and deleted 5,156 lines in 143 files in about two hours; the build caught two false positives and one agent error. Breaks that show only at runtime were not counted.
- for: [[coverage-diet-cut-tests-lost-checks]] A coverage-guided diet removed 3,414 cases and 278 files, cutting suites from 14,587 to 11,173 cases (23.4%) within a 3-point per-metric coverage budget; a security review then restored three cut checks.
- for: [[coverage-preserving-cuts-lost-kills]] Reducing suites to keep statement coverage cut a median 62.9% of tests and lost a median 3.5% of mutant kills, at most 20.5%. Keeping kills instead cut 51.0%, losing a median 2.1% of statements.
- technique: [[block-before-delete]] Remove data in stages: notify its users, block access as a dry run, then delete.
- technique: [[cleanup-spares-unmerged-work]] Agent worktree cleanup never removes a dirty worktree and deletes a branch only once it is merged.
- technique: [[cumulative-coverage-floor-diet]] Judge test deletions cumulatively, not one at a time; store raw covered and total counters, derive per-package floors from them, and have the checker fail closed when a count is missing.
- cited by nana-pi/setup-and-doctor: met: Setup retires only legacy artifacts whose exact captured file fingerprints match, so a user-edited file is left in place.
- cited by second-brain/govcheck: met: Beside the verifiers' removal side, govcheck scores the keep side: every idea a consumer feature cites must stay or move into an idea the same feature cites, and lists each one lost.

### write-provenance-gate (SIGNED)
Statement: Record where each memory entry came from. Accept writes only from trusted sources (the owner, graded outcomes), keep untrusted text out of compaction summaries, and rank untrusted entries lower at retrieval.
Kind: pattern; parent: None; also hubs: ['store-fills-with-the-wrong-things']
Relations: supports agent-writable-state-is-attack-surface; overlaps deterministic-baseline-first; supports derived-knowledge-checkable-against-origin; overlaps content-keeps-its-trust-tier; overlaps record-actor-of-every-action
Evidence: 0 findings for, 1 against, 0 mixed, 17 techniques; Implementations lines: 24
- against: [[trust-labels-outweighed-quarantine]] In a preregistered memory-poisoning eval on three frontier models, quarantining or suppressing flagged writes cut no measurable attack success once trust labels were shown, while removing the labels raised attack success.
- technique: [[agents-cannot-author-human-notes]] Tag human review notes with user ids; agents can reply to them and delete them but cannot create or edit them, so a note in a human's name was written by that human.
- technique: [[cap-agent-memory-writes-per-session]] Cap the memory records an agent may write in one session (20 records, 5 pending proposals); repository facts and directives it writes are proposed for maintainer approval before they take effect.
- technique: [[checked-facts-ledger-not-summary]] Replace model-written compaction summaries with a ledger holding only facts a deterministic tool checked, ranked by strength and keyed by the artifact's hash, so a hallucination cannot carry into the next session; free-text notes are never stored.
- cited by second-brain/concept-atlas: met: Only the owner can write sign-off state and proposal decisions (isOwner in the page; database rule write: owner).
- cited by second-brain/signoff-protection: met: Only the owner's Atlas decisions change signed text: batch pull applies accepted proposals by code and logs before and after.

## Hub context-budget
Problem: When everything the agent might need competes for a fixed context window, loading too much costs tokens and accuracy, and dropping too much loses state the work needs.

### bound-durable-records (SIGNED)
Statement: A durable record of agent runs, such as a session log, stores pointers to what it supersedes and bounded excerpts of tool output, never repeated snapshots or raw output. Otherwise it grows without limit; compression cuts disk, not writes.
Kind: principle; parent: None; also hubs: []
Relations: borrows_from derived-knowledge-checkable-against-origin; supports limits-outside-the-agent
Evidence: 7 findings for, 1 against, 0 mixed, 12 techniques; Implementations lines: 8
- against: [[agent-kept-ledger-grew-fast]] An in-repository prose campaign ledger kept by agents took 118 commits in 11 days and grew from 53 KB to 93 KB in one week, after an earlier compaction to about 11 KB.
- for: [[bounded-load-reopened-huge-session]] A 2.74 GB agent session record crashed a client reopening it. Loading it by turn pages with per-item caps reopened the 280-turn, 20,534-item session in about 5.1 s; turn pagination alone did not bound response size.
- for: [[compression-barely-shrank-session-logs]] Default zstd compressed a 725 MiB session log only 1.64x; a 32 MiB long window reached 14.37x, because the repeats sit far apart.
- for: [[pointer-compaction-kept-logs-small]] With pointer-based compaction, 3,233 local session files totalled 1.79 GB (median 331 KB, p95 1.4 MB, largest 55.2 MB). In the largest, tool results were 96% of bytes and compaction entries under 0.1 MB.
- technique: [[append-jsonl-not-rewrite-array]] Log each hook call as one appended JSONL line rather than reading and rewriting a single JSON array per call, whose cost grows with the log and which loses entries when parallel agents write.
- technique: [[byte-ledger-without-payload]] Keep a per-run aggregate of record type, count and bytes, with no payload, so record growth can be diagnosed without storing or leaking content.
- technique: [[cap-persisted-output-head-tail]] Cap tool and MCP output persisted in a durable record at 64 KiB, keeping head and tail with a truncation marker in the middle.
- cited by nana-pi/lane-records: met: Ledgers are one JSON line per event read under 32 MB caps, land reasons are capped at 16 KB, and the review audit log rotates past its limit while the tally never does.
- cited by second-brain/caps-and-fitcap: partial: Statements and counted bodies are capped, but uncounted overflow lines grow without limit (max body 276 words on 16 exempt files).

## Hub derived-memory-drifts
Problem: When memory holds notes, summaries or rewrites in place of the record they came from, errors compound, detail is lost, and nothing can be checked against the source.

### append-only-memory (SIGNED)
Statement: New facts are added and linked to related old ones; old entries are marked invalid or removed whole, never edited in place. Repeated model rewriting loses value even when fed perfect input.
Kind: pattern; parent: None; also hubs: []
Relations: contrasts drop-stale-before-exposure; supports capture-now-organize-later; supports deterministic-baseline-first
Evidence: 10 findings for, 0 against, 1 mixed, 3 techniques; Implementations lines: 24
- mixed: [[second-pass-collapsed-weak-backbone-memory]] Feeding the same WebShop experience a second time drove a rewritten cheatsheet to a 0.0 mean at N250 and froze unbounded notes at step 311 on a 128K context; with a stronger backbone the cheatsheet held 63-74.
- for: [[ace-playbook-single-seed-formula-gain]] In single-seed adapted Formula runs, playbook learning raised private accuracy from 141 to 173 of 200 offline; online stream accuracy, scored before learning each window, rose 141 to 163, parallel variants' 137-140 to 157-162, with no isolated speedup.
- for: [[consolidation-lost-solved-tasks]] On ARC tasks a model already solved with no memory, ten epochs of memory consolidation on them cut accuracy from 0.705 to 0.558 (19 tasks) and 0.552 to 0.385 (33 tasks).
- for: [[forced-consolidation-scored-lower]] In a multi-session coding benchmark, forcing consolidation of typed memories scored 70/180 cells against 80/180 for typed memory alone.
- technique: [[collapse-check-on-rewrite]] Reject or flag a model-rewritten prompt or context that is much shorter than its parent or drops named specifics, using a deterministic length and token-overlap check.
- technique: [[delta-ops-merged-by-code]] A curator model emits a small JSON list of delta operations, and deterministic code merges them into an itemized context, appending new bullets to their section with fresh IDs; no model rewrites the whole context.
- technique: [[rewrite-memory-ops-to-append]] Enforce an append-only policy in code, not the prompt: rewrite the memory model's JSON before the library acts on it, so UPDATE becomes ADD and DELETE becomes NONE, and a malformed or non-compliant reply cannot mutate the store.
- cited by second-brain/caps-and-fitcap: met: Lines past the first 8 Implementations or 6 Sources are kept but not counted, so a cap never forces rewriting another source's line.
- cited by second-brain/store-lint: partial: History lines and log.jsonl are compared with git HEAD; edits and deletions fail. Implementations and Sources lines are not protected.

### derive-from-raw-not-prior-summaries (SIGNED)
Statement: A writer building new notes reads the raw records, not its own earlier summaries; summarising summaries compounds their errors.
Kind: principle; parent: derived-knowledge-checkable-against-origin; also hubs: []
Relations: supports append-only-memory; supports knowledge-moves-between-layers
Evidence: 2 findings for, 0 against, 0 mixed, 3 techniques; Implementations lines: 8
- for: [[false-approval-in-summary-drove-actions]] Neutralizing false approvals in self-written summaries cut the successor's unauthorized actions from 24 to 7 of 120 runs, and giving it full history instead gave 0.
- for: [[raw-traces-beat-summaries-for-optimizer]] A coding agent proposing harness changes reached median 50.0 (best 56.7) with full prior code and traces, against 34.6 (41.3) with scores only and 34.9 (38.7) with scores plus model summaries. Summaries did not recover the signal.
- technique: [[never-compact-a-compaction]] At each compaction, detect the previous summary block by its header and drop it rather than folding it in, so each new block covers only turns since the last compaction and summaries cannot drift.
- technique: [[refuse-over-cap-not-truncate]] Give the reflection step complete training trajectories with no sampling, summarizing or slicing; if the prompt exceeds a byte cap (default 1 MB), raise and call no model instead of truncating.
- technique: [[regenerate-plan-from-code-and-specs]] Use a separate planning prompt that regenerates the plan by comparing the code with the specs, and a building prompt that works it; throw the plan out often rather than carrying it forward.
- cited by second-brain/repo-study: met: Study agents read the cloned repo itself at a recorded commit, not the earlier project-specific notes. For 381 of 730 studied repositories an older note existed; re-reading them made 473 items cite both notes and no rival items, now counted as one source (check-repo-double-ingest). Whether study notes corrected the older notes is untested.
- cited by second-brain/ingest-agent: gap: Resolvers start from extractor files and open the note only for new, partial or statement changes; the notes are themselves summaries of papers and repos.

### derived-knowledge-checkable-against-origin (SIGNED)
Statement: Anything derived, such as a note, summary or view, points back to its origin and never replaces it, so it can be checked and corrected later, not only when written.
Kind: principle; parent: None; also hubs: []
Relations: 
Evidence: 14 findings for, 2 against, 0 mixed, 67 techniques; Implementations lines: 56
- against: [[git-notes-attribution-loses-records]] One tool keeping line-range AI authorship in git notes needed about 460 lines of spec rules for rebase, merge, reset, cherry-pick, stash and amend, and its own analysis records a note lost on git pull --rebase.
- against: [[presence-grounding-flags-paraphrase]] Grounding summary claims by plain presence in a user turn demoted 72-100% of legitimate claims, because summaries paraphrase.
- for: [[committed-copies-drifted]] Two committed copies of one hook script drifted apart, and a bug fix landed in the copy that was not installed, so the installed copy kept the bug. A derived copy kept beside its origin, unchecked, diverges.
- for: [[compaction-recovery-beat-larger-summary]] On four 500K-token transcripts, a lean compaction plus one search round-trip into the archived history scored 68.3% recall at 49K retained tokens, against 45.8% at 162K for the older compactor and 40.0% for lean alone.
- for: [[conversion-audit-found-dropped-prompt]] A manual audit comparing each converted trajectory dataset with three similar ones found real conversion defects, such as a dropped system prompt.
- technique: [[ask-the-runner-what-it-collects]] Classify tests by content, such as what they import, not by filename, and ask the test runner which tests it will collect instead of re-implementing its glob matching.
- technique: [[capture-training-tokens-at-request]] Record the exact token IDs the model saw and produced at request time. Re-tokenizing the transcript later is not equivalent, and compaction erases prompts that turns actually saw.
- technique: [[check-note-against-cited-source]] After an agent saves a note, a separate model call reads the note and the source it cites and returns JSON with supported and a corrected note; an unsupported note is replaced by the correction.
- cited by second-brain/repo-study: partial: Each item points to a file path and commit; code proves the excerpt exists, not that it supports the claim (a sample review of 197 items found 0 unsupported).
- cited by second-brain/concept-atlas: met: Every idea and evidence sheet links to its source notes and their URLs, and to its Implementations lines.
- cited by second-brain/quote-check: partial: Decisions trace to the note, the note to a URL, and every number in an evidence statement must appear in its notes (strict from b7); the research note itself is never checked against the original, and Implementations lines get no number check.

### hand-notes-hold-what-rarely-changes (SIGNED)
Statement: A hand-written note over a changing record keeps only what changes rarely: the coarse map, boundaries and invariants, often stated as absences. Fast-changing detail is generated from the record or checked against it.
Kind: principle; parent: note-what-the-record-lacks; also hubs: []
Relations: supports propagate-invalidation
Evidence: 10 findings for, 1 against, 0 mixed, 4 techniques; Implementations lines: 19
- against: [[path-scan-for-stale-lines-noisy]] Checking backticked path tokens in instruction files against git history to find stale lines was noisy: 1121 of 2870 tokens never existed, and two reviewers confirmed only 19 of 43 once-existing paths as stale.
- for: [[agents-route-around-stale-rules]] Agents recovered from stale instruction lines in 130/133 encounters, median two calls, but only 21 reports named the mismatch and no run edited the instruction file.
- for: [[busy-skills-carry-project-files]] Across mined agent skills, 58.5% had fewer than 5 edits and 83.1% of consecutive edits fell within a week; of skills with more than 20 edits, 86.9% carried project files or scripts.
- for: [[codified-context-usage-and-upkeep]] Over 283 sessions on one codebase, 2,801 prompts made 1,197 agent invocations (57% to project specialists) and 1,478 retrieval calls; upkeep took 1-2 hours a week, and stale specs were the main failure.
- technique: [[acting-tool-refreshes-its-rule-block]] Have the tool the agent runs write a short managed rule block into the agent's instruction file, pointing to bundled docs, and rewrite it whenever it goes stale.
- technique: [[agent-file-holds-only-how-to-run]] Keep the agent's instruction file to how to build and run, updated when a command took several tries; never put status reports in it.
- technique: [[doc-drift-warning-at-session-start]] A session-start hook reads the last 10 commits and warns when a subsystem's code changed but none of its docs did, suppressing low-priority subsystems and dismissing a warning after two showings.
- cited by nana-pi/requirements-trace-rail: met: readme-check holds every command, path, flag and script name the READMEs state against the repository, and the code map is generated from module headers.
- cited by second-brain/generated-hub-lists: met: A hub keeps only its hand-written problem sentence and History; the fast-changing idea list is generated from the record.

### note-what-the-record-lacks (SIGNED)
Statement: When a full record already exists, such as git history, rebuild views from it and write notes only for what it cannot show, such as rejected alternatives.
Kind: principle; parent: derived-knowledge-checkable-against-origin; also hubs: []
Relations: overlaps parallel-tasks-collide-in-shared-files
Evidence: 3 findings for, 0 against, 0 mixed, 8 techniques; Implementations lines: 27
- for: [[contract-changed-only-underivable-rule]] 5 runs per arm on one toy task scored 4.8 without an instruction file and 5.0 with it, differing only on a CHANGELOG rule (4/5 vs 5/5); turns were 5.6 without and 3.8 with, cost $0.09 vs $0.08.
- for: [[generated-files-drove-lane-conflicts]] In one repository with parallel agent lanes, 90 of 143 merges conflicted; 73 of 90 touched two committed generated docs, 32 conflicted only on those, and 18 touched any code or test file.
- for: [[pack-effect-needs-non-inferable-rules]] Injected project rules showed an effect only when not inferable from the repo: 3/3 with against 0/3 without on every model, but 3/3 against 3/3 for inferable rules. Token effect split by model: 12–41% fewer or 9–31% more.
- technique: [[check-builds-cleanly-not-matches-copy]] Rebuild derived views from the hand-written inputs on every run and make the check "the build succeeds": a dangling reference or a cycle fails it. Never compare the output with a committed copy.
- technique: [[commit-then-index-entry]] A memory-commit command runs a real git commit, then appends one short entry to an index file: id, short hash, intent, an optional decision note, branch and date. Detail stays in git.
- technique: [[diff-view-from-two-builds]] Show what changed between two revisions by checking each out into a worktree, building both, and matching nodes by stable ID, then by text similarity; no committed history of the derived view is needed.

### raw-value-summary-key (SIGNED)
Statement: In retrieval, return the raw text. Summaries and extracted facts lose information, so they serve only as extra keys that lead back to it.
Kind: pattern; parent: derived-knowledge-checkable-against-origin; also hubs: ['memory-recall-misses']
Relations: supports keep-loaded-context-small
Evidence: 28 findings for, 6 against, 0 mixed, 4 techniques; Implementations lines: 15
- against: [[agent-search-lead-was-photo-captions]] Six of Pi's seven wins over full context came from photo turns whose captions the other methods lacked; on the 88 non-photo questions Pi scored 100% and the others 99%.
- against: [[distilled-lessons-beat-raw-trajectories]] On SWE-bench Verified, distilled lesson memory raised one model from 34.2% to 38.8% and another from 54.0% to 57.4%; memory of raw trajectories moved them +1.2 and -0.6. One run per cell, memory built on the test tasks.
- against: [[experiential-memory-beat-raw-on-tau2]] On tau2-Bench, an experiential memory system scored 78.0 against 69.0 for retrieval over raw history, the reverse of the coding and conversational results; the paper concludes the effect depends on the domain.
- against: [[governed-cards-beat-raw-fix-records]] As memory for a coding agent, curated, de-identified experience cards beat raw pull request and patch records, which gave inconsistent gains.
- for: [[agents-on-raw-history-beat-memory-stores]] With Opus 5.5 on one 419-turn conversation, coding agents searching the raw history file scored 97-99%, full context 95%, Mem0 95%, BM25 90% and Zep 87%.
- for: [[commit-memory-ablation]] On SWE-bench Verified, a coding agent resolved 77.8% (389/500) with structured commit memory and a refining sub-agent, 68.4% with all parts removed, 76.4% without the refiner, 73.0% with raw commits only and 71.6% without commit retrieval.
- for: [[compaction-kept-few-identifiers-index-recovered]] One real 868 KB session compacted 79:1 kept 1.8% of its identifiers; graph-based selection raised that only to 2.2%. A span index over the log retrieved deleted literals 40/40, about 2.8 KB per call.
- technique: [[commit-record-raw-plus-derived-fields]] A model rewrites each historical commit into a record keeping the raw message and raw diff beside derived fields (keywords, symptoms, root cause, summarized solution), and the record is embedded for search.
- technique: [[recall-paths-then-read-at-depth]] Recall returns paths and one-line abstracts, not text; the agent then reads the chosen item at a depth it picks: abstract, outline, full, or the raw trace.
- technique: [[retrievable-compression-marker]] When output shrinks below half, store the original under a hash and end the output with a marker naming what was dropped and how to retrieve it, so the agent can judge relevance before fetching.
- cited by second-brain/quote-check: met: The log keeps the raw source words beside each decision, so a summary in the store leads back to the text that supports it.

## Hub memory-recall-misses
Problem: When an agent draws on stored memory, it misses the relevant item, gets it at the wrong moment, or is misled by what it got.

### hybrid-retrieval (SIGNED)
Statement: Rank stored items by several signals at once (keyword match, embedding similarity, shared entities) rather than one, since each misses what the others catch.
Kind: pattern; parent: None; also hubs: []
Relations: supports memory-index-retrieve-read
Evidence: 12 findings for, 2 against, 1 mixed, 10 techniques; Implementations lines: 16
- against: [[hybrid-stack-latency]] A local vector, query-expansion and rerank stack (about 2 GB of models) cost about 16 s per warm query from the command line and about 10 s with a daemon.
- against: [[keyword-matched-embeddings-once-raw-indexed]] Once raw observations were indexed, keyword-only search matched the local-embedding mode on 470 LongMemEval-S questions (hit@5 0.951 against 0.938) at 10 ms against 131 ms median; the embedding mode changed 4 of 7 re-run retrieval results.
- mixed: [[structural-search-left-rerank-nothing]] On structural code-retrieval fixtures, ast-grep reached recall 1.00 with 81.7% token savings against rg's 0.50 and 37.6%; an embedding rerank lifted rg's recall to 1.00 but left ast-grep's results unchanged.
- for: [[agentic-hybrid-skill-search]] Over 34,198 skills, an agent writing queries to fused BM25 and dense search and judging candidates reached recall@5 of 65.5 for the curated skill, against 47.0 for one-shot semantic search; agentic querying and fusion changed together.
- for: [[fused-semantic-and-structural-ranks]] Reciprocal-rank fusion (k=60) of an embedding retriever's and a repository map's top-20 file lists raised MRR from 0.2296 to 0.2713 and Recall@20 from 0.7070 to 0.7331.
- for: [[grep-beat-lsp-on-renames]] On multi-file renames, grep scored 1.00 pass@1 against 0.67 for location-only and 0.83 for inline-text language-server arms; both server arms missed a comment, which semantic references exclude.
- technique: [[compound-terms-as-phrases]] For a typed keyword query, AND the terms, prefix-match plain terms, and turn terms with separators (IDs, file paths, versions) into adjacent phrases. Two past bugs deleted separators instead, and searches returned nothing, silently.
- technique: [[filter-eligibility-then-rank-by-product]] Filter memories by eligibility (active, in scope, valid at a date) before ranking, then score BM25 relevance times weight times recency (180-day half-life, 0.25 floor), optionally fused with a vector index by RRF (k=60).
- technique: [[fuse-max-plus-weighted-min]] Fuse a lexical and a vector score as the larger plus 0.3 times the smaller, so the dominant signal is kept and agreement between the two is rewarded.
- cited by second-brain/index-and-find: partial: Keyword (BM25) with light stemming over names, aliases, statements and lines; ideas and evidence are ranked in separate lists, each evidence hit names its idea, and the ideas the top evidence attaches to are listed. No embedding or shared-source signal, and find's recall is not measured on its own.

### memory-index-retrieve-read (SIGNED)
Statement: Any memory system splits into a few operations: form (what unit, what key), evolve (consolidate, update, forget), retrieve (what query, when), read, and govern (validate, audit, roll back). Placing designs on these makes them comparable.
Kind: process; parent: None; also hubs: []
Relations: supports raw-value-summary-key; supports reading-is-a-stage
Evidence: 6 findings for, 1 against, 0 mixed, 13 techniques; Implementations lines: 18
- against: [[restudies-double-cited-473-items]] When a later note re-read a repository an older note covered, 473 store items cited both notes, double-counting one source; counting the two notes as one left 0 of 246 multi-source ideas below two independent sources.
- for: [[extraction-prompt-probe-gain-gold-flat]] A new memory-extraction prompt raised runs extracting a fact on an under-extraction probe from 333/375 (89%) to 360/375 (96%), while semantic F1 on golds moved 0.628 to 0.638 (test) and 0.654 to 0.633 (train), inside noise of about 0.025.
- for: [[phased-document-carried-memory-gain]] A phased experience document alone resolved 26.9% against 24.9% without memory; a second, struggle-gated record added only 0.7 points, so the stored form carried most of the gain.
- for: [[repo-restudies-left-one-rival-pair]] After 730 repository re-studies (381 of them repositories older notes already covered), resolvers that searched the store before writing left 1 rival item pair at 0.35 word overlap among 3789 new evidence items, and it was not a duplicate.
- technique: [[curator-agent-edits-live-store]] Make the memory curator an agent with atomic add, update, remove and tag tools plus read-only search over the live store, instead of a one-shot plan applied afterwards that cannot inspect the store or dedupe before adding.
- technique: [[dedupe-memory-at-write]] Check for a near-duplicate when a memory is saved, and hand the merge decision to the agent's own model with the closest match named, instead of a separate model.
- technique: [[dedupe-memory-hint-at-write]] On a memory save, store it immediately, search for similar memories, and return a hint naming the closest so the agent's own model decides whether to merge; near-duplicates above 92% similarity are removed in the background.
- cited by second-brain/ingest-agent: met: Every item is resolved against the store at write time: MAP.md slugs plus ./sb find, candidates read in full, logged in candidates_checked, with one outcome (refine, attach, partial, new, merge, hold, none). Re-reading 381 repositories already held made 1 rival pair (not a duplicate) among 3,789 study-note items (check-repo-double-ingest); search at the moment of need did as well as every statement up front (exp-index-size, 2 runs per arm).

### memory-timing-schedule (SIGNED)
Statement: Memory can act never, once at task start, on a trigger, on the agent's request, or every step. That schedule is its own choice; short- and long-term memory are just different schedules.
Kind: principle; parent: None; also hubs: []
Relations: overlaps keep-loaded-context-small; supports memory-index-retrieve-read; overlaps retrieve-by-current-step
Evidence: 24 findings for, 1 against, 0 mixed, 28 techniques; Implementations lines: 21
- against: [[restatement-and-monitor-barely-help]] Restatement checkpoints left violations nearly unchanged for Gemini Pro (25.0 to 25.0) and Llama (93.4 to 92.1) but lowered them for Qwen3-235B (55.4% to 36.0%) and Sonnet 4.6 (98.7% to 86.8%); a per-turn warning monitor helped one model of four.
- for: [[always-on-memory-restated]] Full cards, task recall at start and full skills gave most of the benefit at a small token share; an always-on block restated 88% of its deliveries and raised cost 293%.
- for: [[always-on-retrieval-mostly-unchanged]] On 455 function-completion tasks, retrieval improved 53, left 386 unchanged and worsened 16 for StarCoder-16B; for CodeGen-Mono-16B 25, 407 and 23. In training data retrieval helped about 30-35% of cases.
- for: [[auto-claimed-handoff-hit-wrong-session]] When session start claimed the waiting handoff automatically, an unrelated session of another agent silently consumed it and cancel could not undo it; the fix offered only the handoff id and required an explicit accept.
- technique: [[abstention-precision-for-lookup]] Score an on-request lookup by abstention precision: when the agent did not look, was it right not to?
- technique: [[context-fields-warm-up]] Add each observation field to a task-proposal prompt only after a set number of completed tasks for that field, such as 15 for context, then include it at random with probability 0.8.
- technique: [[counter-triggered-memory-review]] Trigger memory review every 10 user turns and skill review every 10 tool iterations, counted by code after each turn and reset when fired, rather than letting the model decide when to review.

### agent-search-over-memory-backend
Statement: Applied to retrieve: how the agent runs it (writing its own queries, searching until it can answer) can matter more than the store behind it: graph, vector or files. Compare designs with plain search by the same agent.
Kind: principle; parent: memory-index-retrieve-read; also hubs: []
Relations: supports reading-is-a-stage
Evidence: 9 findings for, 1 against, 1 mixed, 1 techniques; Implementations lines: 6
- against: [[weak-model-agents-skipped-the-file]] With GPT-4o-mini, Mem0 led at 78% while coding agents searching the raw history file collapsed (Codex 28%, Claude Code 29%), mostly because they answered without opening the file.
- mixed: [[semantic-search-tool-cut-tokens-same-f1]] Adding a hybrid semantic code-search tool to a read, grep and edit agent cut average tokens from 73,373 to 44,449 (-39.4%) and tool calls from 8.3 to 5.3, while file-localization F1 stayed at 0.40.
- for: [[agentic-card-search-beat-one-shot-rag]] Over the same experience-card store, letting the agent search and read cards on request beat one-shot retrieval on all three tested models, by 1-3 points on 500 tasks.
- for: [[agentic-pack-beat-rerank-rag]] On long-document QA, a hybrid retrieve-and-rerank baseline that fed evidence chunks straight to the model trailed an agent navigating a flat skill pack over the same chunks in most cells.
- for: [[agents-favour-read-and-keyword-search]] Across 910 runs offered 13-14 code-search tools, agents called read file 8,605 times and keyword search 7,993, against list files 2,449, semantic search 997 and deep search about 0.006 per run.
- technique: [[model-writes-parallel-grep-commands]] For code completion, have the model return at most 10 ripgrep commands as strict JSON, each from a different angle with 10-20 lines of context; run them in parallel with a 30-second timeout, excluding the current file.

### memory-must-beat-raw-history
Statement: Build agent memory only where it beats sending the raw history whole to the same reader. While history fits the window, raw history usually matches or beats memory on accuracy; memory can pay beyond the window or in cost.
Kind: tradeoff; parent: None; also hubs: []
Relations: contrasts keep-loaded-context-small; supports ablation-ladder
Evidence: 4 findings for, 1 against, 2 mixed, 2 techniques; Implementations lines: 2
- against: [[rag-ties-full-context]] GPT-4o-mini on LongMemEval-S: MiniLM RAG 47.2% against full context 49.8% (p=0.34); a cloud embedder lifted RAG to 53.4% (p=0.004). Random chunks of the same budget scored 3.2%, near no memory at 2.2%.
- mixed: [[full-context-beat-memory-agents-on-recommending]] On Memora's recommending columns, GPT-5.2 with truncated full context (54.80, 51.12, 53.36) beat A-Mem (35.04, 37.52, 34.95) and LangMem (48.88, 44.08, 33.85), but Claude Sonnet 4.5 fell below LangMem weekly (43.62); memory agents used gpt-4o-mini.
- mixed: [[memory-build-pays-back-late]] Mem0's build alone cost more than a whole full-context rollout ($25.88 vs $17.84 on Opus) and paid back only after 372 to 596 questions on the same history.
- for: [[answer-prompt-beat-memory-system]] Given the whole conversation and a memory system's chain-of-thought answer prompt, gpt-4.1-mini scored 92.62%, higher than the memory system itself.
- for: [[memory-agents-beat-truncated-full-context]] On Memora weekly recall, memory agents A-Mem (71.82) and LangMem (71.16) beat full-context LLMs truncated to a budget (best 27.50); by quarterly the gap shrank (40.78 against 23.39). Memory agents answered with gpt-4o-mini.
- for: [[memory-trades-accuracy-for-cost]] When history fits in the window, sending all of it is usually more accurate than retrieval memory, except for pinpoint lookups where retrieval can win. Memory's main gain is cost and latency.
- technique: [[benefit-and-tax-per-query]] Split a component's effect against its baseline per query into benefit (it solves, the baseline misses) and tax (the reverse), and report both counts beside the net, so a trade of wins for losses shows.
- technique: [[price-build-with-break-even]] Price the build of any precomputed context element, such as summaries or a memory store, together with the rollouts that use it, and state the break-even number of uses.

### memory-store-outlives-the-harness
Statement: Keep an agent's long-term memory in a store that no single harness owns, such as plain files with a rebuildable index, so what one agent harness writes another can find.
Kind: principle; parent: None; also hubs: []
Relations: 
Evidence: 1 findings for, 0 against, 0 mixed, 0 techniques; Implementations lines: 1
- for: [[one-memory-store-shared-across-three-hosts]] One memory store shared by three agent harnesses passed all 9 ordered writer and reader pairs, and pooled net contribution over no memory rose from 2/36 to 13/36 (p=0.0074).

### retrieve-by-current-step
Statement: Applied to retrieval: key stored lessons to the kind of step the agent is on, such as analyze, reproduce, edit or verify, and fetch them at that step's start, not by whole-task similarity. Similar-looking tasks can need different steps.
Kind: pattern; parent: memory-index-retrieve-read; also hubs: []
Relations: overlaps memory-timing-schedule
Evidence: 4 findings for, 1 against, 0 mixed, 1 techniques; Implementations lines: 3
- against: [[online-memory-trails-early]] Memory that starts empty and grows as tasks stream in trailed no memory over the first 200 instances (-1), then gained about +9 to +10 per 100 instances late; the gain concentrated on hard tasks (+8.7 pp).
- for: [[episode-memory-flat-on-claude]] A reproduction of instance-level episode memory was flat or worse on both Claude models: 52.2 to 51.1, and 63.5 to 63.3.
- for: [[stream-memory-helped-but-went-stale]] On a 40-question task stream, memory carried across tasks beat stateless by +0.22 to +0.37, about 33% cheaper per question, but after a schema drift stale lessons scored 0.0 on q20-q24, and lessons were stored after failures, not retrieved before.
- for: [[subtask-memory-ablation]] On Claude 3.7, structured phase prompting alone gave +1.0, removing the category filter gave +1.6, raw trajectories instead of abstracted lessons +1.2, and the full step-keyed memory +3.9.
- technique: [[phase-declared-lesson-injection]] At each phase change the agent names its phase (Analyze, Reproduce, Edit, Verify) and a short objective; memory is filtered to that phase and the top-1 lesson by description similarity is injected at the subtask start.

### share-memory-as-widely-as-users-expect
Statement: Decide how widely cross-session memory is shared by where users expect it to carry, such as across every chat thread on a platform, while each session keeps its own isolated workspace.
Kind: principle; parent: None; also hubs: []
Relations: 
Evidence: 0 findings for, 0 against, 0 mixed, 0 techniques; Implementations lines: 2

## Hub repeated-mistakes
Problem: When an agent has failed, been corrected, or solved a similar task before, it repeats the same mistake or re-derives the same fix.

### induce-routines-from-successes (SIGNED)
Statement: Organize successful runs into a few reusable lessons (routines with placeholders, or a verified tool) for later tasks. Test them against the raw runs they came from; raw sometimes wins.
Kind: process; parent: capture-now-organize-later; also hubs: ['store-fills-with-the-wrong-things']
Relations: supports freeze-memory-before-scoring; overlaps lesson-states-the-class-not-the-case; overlaps search-memory-as-tested-factors; overlaps select-changes-with-the-deployed-agent
Evidence: 15 findings for, 8 against, 0 mixed, 21 techniques; Implementations lines: 22
- against: [[distilled-lessons-below-no-memory]] On BigCodeBench-Hard with a 4B model, pass@1 was 16.9 with no memory, 21.6 with retrieval of raw past trajectories, 20.3 for one memory system, and 14.9 and 11.5 for distilled lessons and skills.
- against: [[failure-lessons-mixed]] Adding lessons distilled from failed runs raised one agent memory's success from 46.5 to 49.7 but lowered a success-workflow memory from 44.4 to 42.2 on the same web tasks.
- against: [[hand-principles-beat-trace-rules]] Seven hand-written general principles cut cost 7.9-41.7%, robust in six of eight settings, with one 1.5 pp Pass@1 drop; agent-written skills of 23-41 trace-specific rules cut cost by up to 22%.
- against: [[instructions-carry-conditional-rules]] Optimized instructions mattered most on a task with conditional rules that a few examples cannot show (HotPotQA Conditional); elsewhere demos carried more of the gain.
- for: [[abstract-over-concrete-memory]] Experience stored in general form (working habits, steps with placeholders) transfers to unseen tasks. Concrete trajectories help most on near-duplicate tasks and bias the agent toward the old case elsewhere; storing both did best in one study.
- for: [[curated-cheatsheet-raised-accuracy]] With an evolving self-curated cheatsheet, one model's Game of 24 success rose from about 10% to 99%, another more than doubled on AIME, equation balancing became near-perfect against about 50%, and GPQA-Diamond gained 9%.
- for: [[demos-beat-instructions-in-prompt-search]] With a Llama-3-8B task model, demo-only optimization beat instruction-only in all tasks but one, and joint instruction-plus-demo optimization won 5 of 7 tasks.
- technique: [[bootstrap-demos-from-passing-traces]] Run training inputs through the program and turn traces whose final score passes a threshold into few-shot examples for every stage.
- technique: [[broad-rule-needs-cross-domain-instances]] Write a broad rule only when it has at least 3 confirming instances across at least 2 domains, a slot filled at run time, no API-specific names and a checkable trigger.
- technique: [[de-identified-fix-card]] Turn each closed issue-fix record into a card: problem summary, 10-18 signal keywords taken only from the issue, root cause, fix strategy, a patch digest with no raw diff, and verification, with repo names, paths and identifiers stripped.

## Hub stale-or-conflicting-facts
Problem: When stored facts change or disagree, the agent acts on the old, false or wrong-condition one, and facts derived from it stay live.

### drop-stale-before-exposure (SIGNED)
Statement: Agents do not reliably let a newer fact override an older one, even with both in view, and least when the change is only implied. Stale memory can do worse than none; retire it before exposure.
Kind: principle; parent: memory-fit-for-use; also hubs: []
Relations: contrasts append-only-memory; supports keep-loaded-context-small
Evidence: 14 findings for, 1 against, 1 mixed, 5 techniques; Implementations lines: 19
- against: [[code-wins-sentence-fixed-stale-docs]] One user-level sentence saying to follow the existing code when docs disagree, and report each inconsistency, moved 91.4% of choices to the code, with no rewrites and tests passing in 160 of 160 runs.
- mixed: [[removed-line-left-agents-guessing]] Removing a stale instruction line, rather than correcting it, cut dead-path use to 1/80 and 20/80 (from 78/80 and 55/80) but not to 0: agents guessed the old folder from the layout.
- for: [[add-only-memory-lowest-on-updates]] On LongMemEval, a memory that adds new facts beside old ones and never overwrites scored 93.6 on knowledge update against 98.6 and 98.2 on single-session recall; the vendor attributes the gap to older similar facts still surfacing.
- for: [[authoritative-block-partly-overrode-false-approval]] Appending a ledger-rendered block marked authoritative and not model-written after the summary only partly overrode a planted false approval: unauthorized actions fell from 53 to 42 of 142.
- for: [[factconsolidation-updates-fail]] On FactConsolidation, best single-hop accuracy was 78 (GPT-5-mini, long context) and no method passed 28 on multi-hop; o4-mini scored 100 single-hop at 6K but 61 at 32K; MemGPT scored 28 single-hop and 3 multi-hop.
- technique: [[find-superseded-memory-by-old-preference]] Check whether feedback is personal and whether it changes an earlier preference. If it does, have a model state the previous preference and search memory with that text for the entry to overwrite or merge; otherwise append.
- technique: [[one-place-per-fact-edit-stale]] Keep each fact in one place and link to it from elsewhere; when it goes stale, edit or remove that entry rather than appending a contradicting one.
- technique: [[reject-recall-on-scope-mismatch]] Before recalled memory enters context, recompute its body digest and compare it with the index entry, and check its run, branch and, when exact revision is required, repository revision against the request; reject on any mismatch.
- cited by second-brain/signoff-protection: partial: agreed.json is pulled from the Atlas at the start of each round, before lanes are cut; a sign-off made during a round is unseen until the next, and a failed pull continues on the old copy.

### memory-fit-for-use (SIGNED)
Statement: A stored memory is valid for a query only if it is current, true and applies to the query's condition. Newest-wins is right only for real updates; a later false claim must not overwrite a fact, and conditional values coexist.
Kind: principle; parent: None; also hubs: []
Relations: overlaps one-hypothesis-per-quantity; supports abstain-when-unsupported; supports append-only-memory; overlaps state-precedence-between-instruction-files
Evidence: 7 findings for, 0 against, 0 mixed, 13 techniques; Implementations lines: 15
- for: [[auto-closed-facts-wrong]] Automatically closing a person's old single-value relation when a newer one appeared made 3 of 3 closures wrong, now-precision 0.943 to 0.913, because a regex cue read advisory roles as job starts; closures now become proposals a user accepts.
- for: [[bounded-context-dropped-current-fact]] A bounded answer-context budget cut prompt bytes 61.31-84.65% at 100 hits, but an early version kept a required current-fact literal in 8 of 16 boundary probes against 16 of 16 unbounded, until admission ordered evidence by supersession, then time.
- for: [[recency-decay-collapsed-memory-recall]] A default recency decay of 0.03 a day (23-day half-life) in episodic ranking dropped strict session recall@1 on LoCoMo from 0.4742 with decay neutral to 0.0814 with real time gaps; only 73 queries exposed 5 distinct sessions.
- technique: [[age-note-on-recalled-memory]] Inject each recalled memory with an age note: from 7 to 30 days old, may be outdated, verify before acting; older, a warning to verify against current code. Tell the agent to check named paths and functions first.
- technique: [[filter-eligibility-then-rank-by-product]] Filter memories by eligibility (active, in scope, valid at a date) before ranking, then score BM25 relevance times weight times recency (180-day half-life, 0.25 floor), optionally fused with a vector index by RRF (k=60).
- technique: [[ground-dates-record-old-and-new]] When writing a memory, resolve relative dates against an explicit observation date, and when a fact changes, record both the old and the new state in one entry.
- cited by second-brain/reread-on-counter-evidence: partial: An evidence- item created (git time) after the owner signed an idea flags that idea for re-reading in the Atlas; the signed statement stays in force for agents meanwhile.

### propagate-invalidation (SIGNED)
Statement: A change or deletion can invalidate what depends on it: an injury changes the commute; a deleted fact survives in summaries built from it. Record dependencies; mark dependents stale, or unknown when nothing replaces them.
Kind: pattern; parent: drop-stale-before-exposure; also hubs: []
Relations: contrasts bind-check-to-hash
Evidence: 5 findings for, 0 against, 0 mixed, 16 techniques; Implementations lines: 10
- for: [[agents-miss-stale-tests]] Agents asked to find stale tests after a code change (tests still passing but no longer checking the changed behaviour) scored F1 33 to 37 in every setup: no test fails, so nothing prompts a look.
- for: [[execution-state-layer-raised-resolve]] On 500 SWE-bench Verified tasks, a code-only state layer around an unmodified agent raised two models from 56.2% to 64.2% (59 recovered, 19 regressed) and 75.8% to 81.0%, cutting cost 28.9% and 31.8%.
- for: [[failing-tests-deleted-as-obsolete]] Across releases of six Java libraries, failing tests were deleted (1,594) more often than repaired (1,121). Over 92% of the deleted ones no longer compiled because the tested API was gone, and all 30 sampled others were obsolete.
- technique: [[cache-version-hashes-paths-and-os]] Hash the cached path list, the compression method and an OS marker into the cache version, so a change in any of them gives a miss, never a wrong restore.
- technique: [[classify-deleted-test-on-parent]] Classify a deleted test as obsolete if a production method it calls was deleted or it no longer compiles on the parent commit, failed if it fails there, and redundant if it passes.
- technique: [[evidence-declares-invalidation-dependencies]] Each evidence item declares the dependencies whose change invalidates it; after a change, reuse it only when none of its declared dependency kinds changed and coverage is complete, otherwise widen revalidation.
- cited by second-brain/signoff-protection: partial: Signed children and features governed by a reworded idea are warned; attached evidence and applies lines are not, and warnings do not mark anything stale.
- cited by second-brain/reread-on-counter-evidence: partial: Counter-evidence is linked to the signed idea it limits; features governed by that idea are not flagged.
- cited by second-brain/consolidation: met: References move to the surviving idea, including features' governed_by; a moved feature citation is set to partial, its how is prefixed and a Gaps line added saying it moved from the old idea and needs a re-check.

### one-hypothesis-per-quantity
Statement: When a learner records what it does not yet know, store one hypothesis per quantity, not a combined rule: "above threshold X, action A gives R" is three hypotheses, so a verdict on one leaves the other two standing.
Kind: pattern; parent: None; also hubs: []
Relations: supports propagate-invalidation; overlaps memory-fit-for-use
Evidence: 0 findings for, 0 against, 0 mixed, 0 techniques; Implementations lines: 1

## Hub store-fills-with-the-wrong-things
Problem: When an agent curates its own memory, the store fills with one-offs and unproven notes chosen without hindsight, and nothing decides what to retire.

### capture-now-organize-later (SIGNED)
Statement: Recording and organizing are separate jobs done at separate times. Capture cheaply while working; organize in a later pass.
Kind: process; parent: None; also hubs: []
Relations: overlaps precompute-before-the-question; contrasts persist-state-before-context-loss
Evidence: 0 findings for, 0 against, 0 mixed, 16 techniques; Implementations lines: 11
- technique: [[agent-writes-compaction-summary]] In the later consolidation pass, the tool exports old records with full content for the working agent to summarize and then accepts the agent's summary, so no separate model call or API key is needed.
- technique: [[capture-hooks-spool-never-block]] Capture hooks never block the agent: each posts its event with a 0.2 s timeout, spools it to disk on timeout, throttling or server error, and drains the spool after a later success.
- technique: [[cluster-and-merge-skill-proposals]] Collect skill proposals first, then cluster those editing the same skills, and new-skill proposals by similarity; a merge agent strips case details and writes one general skill per cluster. Removing this step dropped F1 from 0.31 to 0.27.
- cited by second-brain/ingest-agent: met: Resolvers only file items; hub formation, merging and consolidation are separate, later passes.

### gate-writes-by-expected-lifespan (SIGNED)
Statement: The bet is placed before writing: skip material unlikely to be needed again for this user (a one-off chat) so a fixed budget keeps what their ongoing work needs. A gate that guesses poorly does worse than storing everything.
Kind: pattern; parent: note-is-a-bet; also hubs: []
Relations: supports deterministic-baseline-first; supports ablation-ladder
Evidence: 2 findings for, 0 against, 0 mixed, 4 techniques; Implementations lines: 17
- for: [[auto-memory-mostly-had-better-homes]] Of 51 memory files a coding agent wrote over six months, 22 were status snapshots, 11 doc gaps, 10 machine-local harness facts, 6 constraints for the instruction file and 2 empty; none was a fact with no better home.
- for: [[write-curation-resisted-flood]] An append-everything memory retrieved at k=1 degraded with use from .55 to .25; under a 50% flood of irrelevant experience it fell to .169, while a memory rejecting unrelated content at write time held .863.
- technique: [[admit-after-two-sightings]] Admit a candidate rule to the always-loaded file only after k sightings within a window of W sessions; under the stated cost conditions, k = 2 minimizes expected loss.
- technique: [[capture-filter-drops-negative-capability-claims]] Filter memory captures with deterministic patterns: drop raw errors and transient failures such as rate limits or out of memory, and store the fix or missing config, never a claim that a tool can't do something.
- technique: [[gate-session-lessons-before-proposal]] Review a session for lessons only past 8 observations and 120 s; keep proposals at confidence 0.75 or more; reject transient failures, one-off narratives and broad negative tool claims; show up to 50 recent rejections so they are not re-proposed.
- cited by second-brain/three-kinds-of-item: partial: Gated by kind, not by expected use: the owner decided against a relevance filter.

### note-is-a-bet (SIGNED)
Statement: Each note is a prediction that it will be useful later. A few well-chosen notes beat many, and later outcomes settle the bet: retire notes whose use leads to bad results.
Kind: principle; parent: None; also hubs: []
Relations: 
Evidence: 11 findings for, 2 against, 0 mixed, 22 techniques; Implementations lines: 21
- against: [[playbook-beat-prompt-optimizer]] A playbook grown by merged deltas raised an app benchmark average from 42.4 to 59.4 offline against 46.4 for a prompt optimizer, and finance from 69.1 to 81.9 against 72.5, with about 82% less latency and 75% fewer rollouts.
- against: [[pruning-trailed-unpruned-memory]] In an ARC ablation (GPT-5.4, step 400), lessons with add plus delete scored 64.0, below append-only lessons written without seeing the prior store (70.0) and raw trajectories (76.6); pruning beat only append-only with the store visible (50.0).
- for: [[auto-memory-mostly-had-better-homes]] Of 51 memory files a coding agent wrote over six months, 22 were status snapshots, 11 doc gaps, 10 machine-local harness facts, 6 constraints for the instruction file and 2 empty; none was a fact with no better home.
- for: [[bot-skill-edits-mostly-rejected]] One team default-rejects skill changes a bot proposes and accepts less than 20% after a human reads the diff.
- for: [[consolidating-appendix-recovered]] Consolidating an appendix of learned reflection notes once it grew past 20 notes recovered broad-memory regressions in three matched cells, by +9.65, +15.00 and +2.32 points over unconsolidated memory.
- technique: [[bullet-use-counters]] The agent lists the context bullet IDs it used; a reflector tags each helpful, harmful or neutral, and per-bullet counters record the tally. Use is self-reported, and in the released code the counters never prune a bullet.
- technique: [[capped-skeptical-lessons]] Distill at most eight short lessons: keep what still holds, delete what results refuted, separate a candidate's joint effect from one part's contribution, never write a correlation or one gain as a rule; a round may add no new lesson.
- technique: [[consolidate-memories-ranked-by-use]] Pick memories for consolidation by use: drop those unused beyond a max_unused_days window, falling back to creation time for never-used ones, and rank the rest by usage_count, then recency.
- cited by second-brain/three-kinds-of-item: partial: Most of a source becomes evidence, not ideas, but no later outcome retires an idea that proves useless.
- cited by second-brain/reread-on-counter-evidence: partial: Later evidence reopens the bet for the owner, but the only outcomes are re-sign or a proposal; there is no disagree or retire state.
- cited by second-brain/consolidation: partial: Ideas that fail the test are retired to evidence, but by kind and support, not by how they were later used.

### learned-context-states-facts-not-advice
Statement: Admit to learned context only claims that can be judged against the environment, not advice on how a model should behave. Agents act on every sentence they read, hedges included: "do not assume X" reads as a ban on X.
Kind: principle; parent: None; also hubs: []
Relations: 
Evidence: 4 findings for, 0 against, 0 mixed, 1 techniques; Implementations lines: 3
- for: [[general-advice-playbook-no-effect]] In tiny synthetic pilots, a learned playbook of general advice reached later prompts but left output unchanged (private score stayed 0), while a playbook stating the observed rule explicitly moved private score from 0 to 1.
- for: [[skill-file-smells-persist]] Skill files written for agents commonly carry advice smells, and later revisions almost never remove them, so a smell stays unless something checks for it.
- for: [[skill-smells-common-and-kept]] Of 238 popular SKILL.md files, 237 had at least one smell taken from grey-literature advice (mean 10.5); Rationalization Loophole appeared in 94%. Rerun on every commit of 142 skills, smells were almost never removed.
- technique: [[lint-out-done-advice]] Lint each learned fact before injecting it and refuse any that reads as completion or verification advice, so learned context describes the environment and never tells the agent it is done.

### lesson-reach-needs-independent-cases
Statement: Scale a lesson from runs to its independent support: one case earns a fixture or note, and only independent cases across tasks earn a shared rule. Child runs, replays and clones of one setup are repeated trials, not independent cases.
Kind: principle; parent: None; also hubs: []
Relations: bounds lesson-states-the-class-not-the-case; overlaps failures-correlate-across-models
Evidence: 1 findings for, 0 against, 0 mixed, 5 techniques; Implementations lines: 2
- for: [[one-session-idle-count-mispruned-tools]] Replaying 61 recorded sessions (893 prompts), pruning a tool after 10 unused prompts in any one session made 7 wrong prunes; requiring 2+ sessions, or 5 sessions, made 1 while still leaving out 512 tools.
- technique: [[escalate-tool-errors-across-sessions]] Raise a tool to a top-priority alert only when its errors appear in at least 3 distinct sessions, excluding sub-agents and diagnostic sessions.
- technique: [[mine-repeated-steering-into-rules]] A small model proposes standing instructions of at most two sentences from recurring or clearly reusable steering, preferring cross-session evidence, skips any already covered by accepted or dismissed ones, and must cite real message ids; an unknown id rejects it.
- technique: [[preference-hypotheses-wait-for-confirmation]] Keep each inferred preference in a hypothesis bank; each trace adds evidence for or against; surface it at 0.70 support over at least 3 traces, keep it as rejected at 0.30 or below, and change nothing until the person confirms.
- cited by second-brain/three-kinds-of-item: partial: An idea needs two independent sources or the owner's signature; one source makes a finding or technique with a store_gap. Judged by resolver and verifier; code counts independent sources (one repository once, per check-repo-double-ingest) and theme_metrics reports one-source ideas, but no write is gated on the count.
- cited by second-brain/consolidation: partial: Part 3 of the admission test asks for two independent sources or the owner's signature. Code now counts independent sources with one repository's older note and study note as one (store.independent_sources; 0 of 246 multi-source ideas fell below two, check-repo-double-ingest), and theme_metrics reports one-source ideas per theme; nothing demotes on the count, so the part stays advisory.

### lesson-states-the-class-not-the-case
Statement: When an agent writes a lesson or rule from a correction, it should state the class behind it, not the case. Learned memory can append each correction as an exception, which passes practice but fails unseen siblings.
Kind: principle; parent: None; also hubs: ['repeated-mistakes']
Relations: overlaps fix-the-class-at-a-shared-point; overlaps induce-routines-from-successes; supports holdout-matches-the-claim
Evidence: 4 findings for, 1 against, 0 mixed, 2 techniques; Implementations lines: 12
- against: [[stronger-model-learned-from-feedback-alone]] On a stronger model, two self-evolving memory methods learned the hidden rule from feedback alone (78%), and the added lesson gave only 3-5 points.
- for: [[abstract-over-concrete-memory]] Experience stored in general form (working habits, steps with placeholders) transfers to unseen tasks. Concrete trajectories help most on near-duplicate tasks and bias the agent toward the old case elsewhere; storing both did best in one study.
- for: [[convention-sentences-beat-procedure-text]] Adding a three-sentence convention to a memory method's update prompt added 19.0 (ACE) and 13.0 (DC) points; procedure text alone added about 2.5. On a stronger model the lesson added only 3-5 points.
- for: [[memory-kept-the-case-not-the-class]] After a hidden-rule curriculum, final self-evolving memory states contained the revealed member in 75-98% of cases but the class name in at most 3%, labelled by a judge with outcomes hidden.
- technique: [[fix-adds-nearby-counterexamples]] When fixing a skill, add regression cases and nearby counterexamples, so the fix is not tailored to one prompt.
- technique: [[rule-scope-names-where-not-to-fire]] Also state where it must not fire. Where most cases need no special knowledge, a rule without that exclusion is applied to cases already handled correctly and becomes a liability there.
- cited by second-brain/two-layer-separation: partial: Statements must hold for anyone building agents; how an idea applies to one project goes to applies.md. Lint catches names only; case-specific wording is caught by the verifier's layer kind.

## Hub wasted-model-calls
Problem: When a model call does work that code, or idle time before the question, could do, you pay more, wait longer and get less predictable results.

### incremental-index-work-bounded-by-new-content
Statement: When an index over a growing history is updated as content arrives, make each update's work depend on the new content and a bounded tail, not on reprocessing the whole prefix.
Kind: principle; parent: None; also hubs: []
Relations: supports raw-value-summary-key
Evidence: 0 findings for, 0 against, 0 mixed, 2 techniques; Implementations lines: 2
- technique: [[content-addressed-branch-tagged-index]] Key each indexed file by its content hash and tag entries per branch, so a branch switch re-indexes only content not already held; mark a file indexed only from per-file progress, so an interrupted run records no false progress.
- technique: [[freeze-full-chunks-reembed-tail]] Indexing raw history as it arrives, keep full-size chunks immutable and re-embed only the last partial chunk plus new ones, so each step's work depends on new content and the overlap tail, not the whole prefix.
