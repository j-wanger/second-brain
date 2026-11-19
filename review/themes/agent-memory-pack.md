# Pack for theme "Agent memory" (agent-memory)

## Hub store-fills-with-the-wrong-things
Problem: When an agent curates its own memory, the store fills with one-offs and unproven notes chosen without hindsight, and nothing decides what to retire.

### capture-now-organize-later (SIGNED)
Statement: Recording and organizing are separate jobs done at separate times. Capture cheaply while working; organize in a later pass.
Kind: process; parent: None; also hubs: []
Relations: overlaps precompute-before-the-question; contrasts persist-state-before-context-loss
Evidence: 0 findings for, 0 against, 16 techniques; Implementations lines: 11
- technique: [[agent-writes-compaction-summary]] In the later consolidation pass, the tool exports old records with full content for the working agent to summarize and then accepts the agent's summary, so no separate model call or API key is needed.
- technique: [[capture-hooks-spool-never-block]] Capture hooks never block the agent: each posts its event with a 0.2 s timeout, spools it to disk on timeout, throttling or server error, and drains the spool after a later success.
- technique: [[cluster-and-merge-skill-proposals]] Collect skill proposals first, then cluster those editing the same skills, and new-skill proposals by similarity; a merge agent strips case details and writes one general skill per cluster. Removing this step dropped F1 from 0.31 to 0.27.
- cited by second-brain/ingest-agent: met: Resolvers only file items; hub formation, merging and consolidation are separate, later passes.

### exceptions-retire-by-check (SIGNED)
Statement: An exception list (known flakes, skipped tests, rules) states for each entry when it retires, and code checks that condition. Entries with no checked exit go stale unseen and keep hiding what they cover.
Kind: process; parent: note-is-a-bet; also hubs: []
Relations: overlaps checks-judged-by-action; overlaps scaffolding-expires-with-the-model
Evidence: 25 findings for, 0 against, 30 techniques; Implementations lines: 18
- for: [[allocation-ratchet-grew-not-braked]] A ceiling on total test lines, raised by one allocation file per change, gained allocation files from 1,045 to 2,355 in one week, and changes reconciled inherited ceiling raises. That the gate became paperwork is an inference.
- for: [[claimed-flake-fixes-often-inadequate]] Four flaky tests were fixed twice because each first fix was inadequate; developers rarely reproduced the flake locally and guessed at the fix, so a closed record did not mean a fixed test.
- for: [[dead-entries-in-reasoned-exemption-list]] In one checker's exemption list, which required a reason per entry but never reported unused entries, 23 of 63 entries matched no text in the files checked, so they could never fire.
- technique: [[auto-close-by-silence]] Auto-close only records the tool itself opened, when (span/(span+silence))^(n-1) < 0.01, the quiet is longer than any past gap and 20 builds passed since the last flake. Reopen only for a failure dated after the close.
- technique: [[baseline-counts-per-line-text]] A committed baseline counts existing violations per path, kind and trimmed line text; each match uses up one count and CI fails only on violations beyond it, used for panics and for global-state mutation in tests.
- technique: [[baseline-known-violations]] When adding a check to code that already breaks it, write the current violations to a baseline file, lower their severity, and fail only on violations not in the baseline; report known against current.
- cited by nana-pi/push-leak-scan: partial: Each identity allowlist entry is pinned by hand with path, counts, reason and a manifest-backed pin, so a changed file voids it; no entry states when it retires.
- cited by second-brain/concept-atlas: met: The verifier chip shows only the latest verdict; a wrong verdict with a later f-<B> line is labelled fixed, so stale flags retire by code.

### gate-writes-by-expected-lifespan (SIGNED)
Statement: The bet is placed before writing: skip material unlikely to be needed again for this user (a one-off chat) so a fixed budget keeps what their ongoing work needs. A gate that guesses poorly does worse than storing everything.
Kind: pattern; parent: note-is-a-bet; also hubs: []
Relations: supports deterministic-baseline-first; supports ablation-ladder
Evidence: 2 findings for, 0 against, 4 techniques; Implementations lines: 17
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
Evidence: 11 findings for, 0 against, 22 techniques; Implementations lines: 21
- for: [[auto-memory-mostly-had-better-homes]] Of 51 memory files a coding agent wrote over six months, 22 were status snapshots, 11 doc gaps, 10 machine-local harness facts, 6 constraints for the instruction file and 2 empty; none was a fact with no better home.
- for: [[bot-skill-edits-mostly-rejected]] One team default-rejects skill changes a bot proposes and accepts less than 20% after a human reads the diff.
- for: [[consolidating-appendix-recovered]] Consolidating an appendix of learned reflection notes once it grew past 20 notes recovered broad-memory regressions in three matched cells, by +9.65, +15.00 and +2.32 points over unconsolidated memory.
- technique: [[bullet-use-counters]] The agent lists the context bullet IDs it used; a reflector tags each helpful, harmful or neutral, and per-bullet counters record the tally. Use is self-reported, and in the released code the counters never prune a bullet.
- technique: [[capped-skeptical-lessons]] Distill at most eight short lessons: keep what still holds, delete what results refuted, separate a candidate's joint effect from one part's contribution, never write a correlation or one gain as a rule; a round may add no new lesson.
- technique: [[consolidate-memories-ranked-by-use]] Pick memories for consolidation by use: drop those unused beyond a max_unused_days window, falling back to creation time for never-used ones, and rank the rest by usage_count, then recency.
- cited by second-brain/three-kinds-of-item: partial: Most of a source becomes evidence, not ideas, but no later outcome retires an idea that proves useless.
- cited by second-brain/reread-on-counter-evidence: partial: Later evidence reopens the bet for the owner, but the only outcomes are re-sign or a proposal; there is no disagree or retire state.
- cited by second-brain/consolidation: partial: Ideas that fail the test are retired to evidence, but by kind and support, not by how they were later used.

### checks-judged-by-action
Statement: Applied to checks: count a finding nobody acts on as a false positive, whether or not it is technically right. Track that rate per check, and reword, demote or retire checks whose findings go unacted.
Kind: principle; parent: note-is-a-bet; also hubs: ['repeated-mistakes']
Relations: supports enforce-advice-at-action-points; overlaps exceptions-retire-by-check
Evidence: 72 findings for, 6 against, 65 techniques; Implementations lines: 48
- against: [[acceptance-rate-depends-on-review-ui]] Where the review UI let reviewers skip a verdict, 34% of generated comments were seen but never evaluated; the other site forced full evaluation, so acted-on rates from the two are not directly comparable.
- against: [[acceptance-varies-by-team]] Engineers accepted 140 of 191 reviewed generated tests (73%); one team accepted 56% and another 89% at similar relevance, so an acceptance rate also measures the reviewing team.
- against: [[forced-resolution-labels-mostly-resolved]] Where authors had to label every LLM review-bot comment, 73.8% were Resolved and 21.3% Won't Fix, but the Resolved share ranged from 55% in one project to 90% in another, so the rate varied by team.
- against: [[rejected-review-comments-often-valid]] 42.0% of rejected bot review comments were valid but clashed with the developer's design or taste, so a rejection is not the same as a wrong finding, and a gate tuned on rejection would suppress real issues.
- for: [[acceptance-rounds-and-old-debt-two-repos]] On two production repos, one agent change took seven rounds over a day and a half, a comparable one two rounds in a day; the classifier gave only false notes, and whole-tree gating flagged old debt (827 findings).
- for: [[accepted-generated-comments-revised-like-human]] Accepted generated review comments led to code revisions as often as human comments, 73.9% vs 73.2% at chunk level on 69 comments; of 119 accepted, 82 went out unedited and 25 shortened.
- for: [[actionability-filter-beat-llm-judge]] A ModernBERT filter trained on about 50,000 past review comments, labelled by whether they led to a code change, added 15 to 20 points; an LLM factual-check judge had minimal effect and was expensive.
- technique: [[acted-on-share-against-finding-count]] Label each checker finding as acted on or not, then plot findings per review against the acted-on share, to test on your own runs whether more findings dilute each one.
- technique: [[actionability-classifier-before-fix]] Pass every review comment through an actionability classifier, checked against hand-labelled comments, and generate a patch only for those it marks actionable.
- technique: [[adversarial-review-prompt-blocks]] Build the review prompt from tagged blocks: an attack-surface list, a finding bar admitting material issues only, grounding rules (no invented files or lines, mark inferences), and calibration preferring one strong finding over several weak ones.

### learned-context-states-facts-not-advice
Statement: Admit to learned context only claims that can be judged against the environment, not advice on how a model should behave. Agents act on every sentence they read, hedges included: "do not assume X" reads as a ban on X.
Kind: principle; parent: None; also hubs: []
Relations: 
Evidence: 3 findings for, 0 against, 1 techniques; Implementations lines: 3
- for: [[general-advice-playbook-no-effect]] In tiny synthetic pilots, a learned playbook of general advice reached later prompts but left output unchanged (private score stayed 0), while a playbook stating the observed rule explicitly moved private score from 0 to 1.
- for: [[skill-file-smells-persist]] Skill files written for agents commonly carry advice smells, and later revisions almost never remove them, so a smell stays unless something checks for it.
- for: [[skill-smells-common-and-kept]] Of 238 popular SKILL.md files, 237 had at least one smell taken from grey-literature advice (mean 10.5); Rationalization Loophole appeared in 94%. Rerun on every commit of 142 skills, smells were almost never removed.
- technique: [[lint-out-done-advice]] Lint each learned fact before injecting it and refuse any that reads as completion or verification advice, so learned context describes the environment and never tells the agent it is done.

### lesson-reach-needs-independent-cases
Statement: Scale a lesson from runs to its independent support: one case earns a fixture or note, and only independent cases across tasks earn a shared rule. Child runs, replays and clones of one setup are repeated trials, not independent cases.
Kind: principle; parent: None; also hubs: []
Relations: bounds lesson-states-the-class-not-the-case; overlaps failures-correlate-across-models
Evidence: 1 findings for, 0 against, 5 techniques; Implementations lines: 2
- for: [[one-session-idle-count-mispruned-tools]] Replaying 61 recorded sessions (893 prompts), pruning a tool after 10 unused prompts in any one session made 7 wrong prunes; requiring 2+ sessions, or 5 sessions, made 1 while still leaving out 512 tools.
- technique: [[escalate-tool-errors-across-sessions]] Raise a tool to a top-priority alert only when its errors appear in at least 3 distinct sessions, excluding sub-agents and diagnostic sessions.
- technique: [[mine-repeated-steering-into-rules]] A small model proposes standing instructions of at most two sentences from recurring or clearly reusable steering, preferring cross-session evidence, skips any already covered by accepted or dismissed ones, and must cite real message ids; an unknown id rejects it.
- technique: [[preference-hypotheses-wait-for-confirmation]] Keep each inferred preference in a hypothesis bank; each trace adds evidence for or against; surface it at 0.70 support over at least 3 traces, keep it as rejected at 0.30 or below, and change nothing until the person confirms.
- cited by second-brain/three-kinds-of-item: partial: An idea needs two independent sources or the owner's signature; one source makes a finding or technique with a store_gap. Judged by resolver and verifier, not counted by code.
- cited by second-brain/consolidation: partial: Part 3 of the admission test asks for two independent sources or the owner's signature; pass 1 kept single-source rules as keep with a note, so the part is advisory.

### lesson-states-the-class-not-the-case
Statement: When an agent writes a lesson or rule from a correction, it should state the class behind it, not the case. Learned memory can append each correction as an exception, which passes practice but fails unseen siblings.
Kind: principle; parent: None; also hubs: ['repeated-mistakes']
Relations: overlaps fix-the-class-at-a-shared-point; overlaps induce-routines-from-successes; supports holdout-matches-the-claim
Evidence: 4 findings for, 1 against, 2 techniques; Implementations lines: 12
- against: [[stronger-model-learned-from-feedback-alone]] On a stronger model, two self-evolving memory methods learned the hidden rule from feedback alone (78%), and the added lesson gave only 3-5 points.
- for: [[abstract-over-concrete-memory]] Experience stored in general form (working habits, steps with placeholders) transfers to unseen tasks. Concrete trajectories help most on near-duplicate tasks and bias the agent toward the old case elsewhere; storing both did best in one study.
- for: [[convention-sentences-beat-procedure-text]] Adding a three-sentence convention to a memory method's update prompt added 19.0 (ACE) and 13.0 (DC) points; procedure text alone added about 2.5. On a stronger model the lesson added only 3-5 points.
- for: [[memory-kept-the-case-not-the-class]] After a hidden-rule curriculum, final self-evolving memory states contained the revealed member in 75-98% of cases but the class name in at most 3%, labelled by a judge with outcomes hidden.
- technique: [[fix-adds-nearby-counterexamples]] When fixing a skill, add regression cases and nearby counterexamples, so the fix is not tailored to one prompt.
- technique: [[rule-scope-names-where-not-to-fire]] Also state where it must not fire. Where most cases need no special knowledge, a rule without that exclusion is applied to cases already handled correctly and becomes a liability there.
- cited by second-brain/two-layer-separation: partial: Statements must hold for anyone building agents; how an idea applies to one project goes to applies.md. Lint catches names only; case-specific wording is caught by the verifier's layer kind.

### record-why-each-instruction-exists
Statement: Applied to instruction files: they only grow, since a line's reason is cheap to note when added and costly to rebuild later. Record each line's failure and whether it recurred, where maintainers see it and the agent does not.
Kind: principle; parent: note-is-a-bet; also hubs: ['context-budget']
Relations: overlaps exceptions-retire-by-check; overlaps scaffolding-expires-with-the-model
Evidence: 10 findings for, 2 against, 1 techniques; Implementations lines: 4
- against: [[deletion-protocol-emptied-prompts]] The comment-driven deletion protocol emptied 12.1% of prompts, against 2.4% without comments, and scored worse on those worlds; the author asks for a person in the deletion path.
- against: [[wild-gain-shrank-under-second-judge]] On WildIFEval the comment gain rested on one LLM judge; a second judge gave 7.8 points, not 11.6. Seeded noise comments stated their own falsification, which flatters the gain (inferred).
- for: [[context-files-edited-mostly-by-addition]] Across 2,303 agent context files, 59 to 67% were edited in more than one commit, a median of about one day apart; edits were mostly additions, and deletions were small (median under 15 words).
- for: [[deleted-rebuttals-hurt-test-first]] Deleting a skill's section of prose rebuttals cut test-first behaviour under "tests after" pressure from 8/10 to 5/10 on two agents; moving each rebuttal into a rationalization-table row kept the arguments.
- for: [[deleting-more-work-prose]] Deleting skill prose that asked for more work (285 lines deleted, 44 added) beat any counter-instruction: one model's speculative mechanisms fell from 20 and 24 to 10 and 9; removing one instruction cut unrequested tests from 12 to 3.
- technique: [[maintainer-only-instruction-comments]] Give each instruction a stable ID and a comment frozen at write time (round, quoted failure, rounds it recurred, approaches tried, replaced text), stripped by code before the executor sees the prompt; delete lines whose failure kept recurring, and duplicates.
- cited by nana-pi/builder-stop-checks: met: Each entry in the ordered check list carries a comment naming the lane round whose loss added it.

### write-skills-as-directives
Statement: Write an agent skill as directives, telling the agent what to do rather than why, and cut what it already knows. Test the skill on a fresh agent with a realistic task, since its author knows too much context.
Kind: principle; parent: None; also hubs: []
Relations: overlaps learned-context-states-facts-not-advice; contrasts learned-context-states-facts-not-advice
Evidence: 0 findings for, 0 against, 1 techniques; Implementations lines: 4
- technique: [[skill-as-directives-tested-fresh]] Keep each skill file under 500 lines; split reference material into separate files one level deep, never nesting references.

## Hub memory-recall-misses
Problem: When an agent draws on stored memory, it misses the relevant item, gets it at the wrong moment, or is misled by what it got.

### hybrid-retrieval (SIGNED)
Statement: Rank stored items by several signals at once (keyword match, embedding similarity, shared entities) rather than one, since each misses what the others catch.
Kind: pattern; parent: None; also hubs: []
Relations: supports memory-index-retrieve-read
Evidence: 13 findings for, 3 against, 10 techniques; Implementations lines: 16
- against: [[hybrid-stack-latency]] A local vector, query-expansion and rerank stack (about 2 GB of models) cost about 16 s per warm query from the command line and about 10 s with a daemon.
- against: [[keyword-matched-embeddings-once-raw-indexed]] Once raw observations were indexed, keyword-only search matched the local-embedding mode on 470 LongMemEval-S questions (hit@5 0.951 against 0.938) at 10 ms against 131 ms median; the embedding mode changed 4 of 7 re-run retrieval results.
- against: [[structural-search-left-rerank-nothing]] On structural code-retrieval fixtures, ast-grep reached recall 1.00 with 81.7% token savings against rg's 0.50 and 37.6%; an embedding rerank lifted rg's recall to 1.00 but left ast-grep's results unchanged.
- for: [[agentic-hybrid-skill-search]] Over 34,198 skills, an agent writing queries to fused BM25 and dense search and judging candidates reached recall@5 of 65.5 for the curated skill, against 47.0 for one-shot semantic search; agentic querying and fusion changed together.
- for: [[fused-semantic-and-structural-ranks]] Reciprocal-rank fusion (k=60) of an embedding retriever's and a repository map's top-20 file lists raised MRR from 0.2296 to 0.2713 and Recall@20 from 0.7070 to 0.7331.
- for: [[grep-beat-lsp-on-renames]] On multi-file renames, grep scored 1.00 pass@1 against 0.67 for location-only and 0.83 for inline-text language-server arms; both server arms missed a comment, which semantic references exclude.
- technique: [[compound-terms-as-phrases]] For a typed keyword query, AND the terms, prefix-match plain terms, and turn terms with separators (IDs, file paths, versions) into adjacent phrases. Two past bugs deleted separators instead, and searches returned nothing, silently.
- technique: [[filter-eligibility-then-rank-by-product]] Filter memories by eligibility (active, in scope, valid at a date) before ranking, then score BM25 relevance times weight times recency (180-day half-life, 0.25 floor), optionally fused with a vector index by RRF (k=60).
- technique: [[fuse-max-plus-weighted-min]] Fuse a lexical and a vector score as the larger plus 0.3 times the smaller, so the dominant signal is kept and agreement between the two is rewarded.
- cited by second-brain/index-and-find: partial: Keyword (BM25) over names, aliases, statements and lines only; no embedding or shared-source signal, and 8,190 evidence items crowd ideas out of the top 8.

### memory-index-retrieve-read (SIGNED)
Statement: Any memory system splits into a few operations: form (what unit, what key), evolve (consolidate, update, forget), retrieve (what query, when), read, and govern (validate, audit, roll back). Placing designs on these makes them comparable.
Kind: process; parent: None; also hubs: []
Relations: supports raw-value-summary-key; supports reading-is-a-stage
Evidence: 6 findings for, 1 against, 13 techniques; Implementations lines: 18
- against: [[restudies-double-cited-473-items]] When a later note re-read a repository an older note covered, 473 store items cited both notes, double-counting one source; counting the two notes as one left 0 of 246 multi-source ideas below two independent sources.
- for: [[extraction-prompt-probe-gain-gold-flat]] A new memory-extraction prompt raised runs extracting a fact on an under-extraction probe from 333/375 (89%) to 360/375 (96%), while semantic F1 on golds moved 0.628 to 0.638 (test) and 0.654 to 0.633 (train), inside noise of about 0.025.
- for: [[phased-document-carried-memory-gain]] A phased experience document alone resolved 26.9% against 24.9% without memory; a second, struggle-gated record added only 0.7 points, so the stored form carried most of the gain.
- for: [[repo-restudies-left-one-rival-pair]] After 730 repository re-studies (381 of them repositories older notes already covered), resolvers that searched the store before writing left 1 rival item pair at 0.35 word overlap among 3789 new evidence items, and it was not a duplicate.
- technique: [[curator-agent-edits-live-store]] Make the memory curator an agent with atomic add, update, remove and tag tools plus read-only search over the live store, instead of a one-shot plan applied afterwards that cannot inspect the store or dedupe before adding.
- technique: [[dedupe-memory-at-write]] Check for a near-duplicate when a memory is saved, and hand the merge decision to the agent's own model with the closest match named, instead of a separate model.
- technique: [[dedupe-memory-hint-at-write]] On a memory save, store it immediately, search for similar memories, and return a hint naming the closest so the agent's own model decides whether to merge; near-duplicates above 92% similarity are removed in the background.
- cited by second-brain/ingest-agent: met: Every item is resolved against the store at write time: ./sb find plus INDEX candidates, read in full, logged in candidates_checked, with one outcome (refine, attach, partial, new, merge, none).

### memory-timing-schedule (SIGNED)
Statement: Memory can act never, once at task start, on a trigger, on the agent's request, or every step. That schedule is its own choice; short- and long-term memory are just different schedules.
Kind: principle; parent: None; also hubs: []
Relations: overlaps keep-loaded-context-small; supports memory-index-retrieve-read; overlaps retrieve-by-current-step
Evidence: 23 findings for, 0 against, 27 techniques; Implementations lines: 21
- for: [[always-on-memory-restated]] Full cards, task recall at start and full skills gave most of the benefit at a small token share; an always-on block restated 88% of its deliveries and raised cost 293%.
- for: [[always-on-retrieval-mostly-unchanged]] On 455 function-completion tasks, retrieval improved 53, left 386 unchanged and worsened 16 for StarCoder-16B; for CodeGen-Mono-16B 25, 407 and 23. In training data retrieval helped about 30-35% of cases.
- for: [[auto-claimed-handoff-hit-wrong-session]] When session start claimed the waiting handoff automatically, an unrelated session of another agent silently consumed it and cancel could not undo it; the fix offered only the handoff id and required an explicit accept.
- technique: [[abstention-precision-for-lookup]] Score an on-request lookup by abstention precision: when the agent did not look, was it right not to?
- technique: [[context-fields-warm-up]] Add each observation field to a task-proposal prompt only after a set number of completed tasks for that field, such as 15 for context, then include it at random with probability 0.8.
- technique: [[counter-triggered-memory-review]] Trigger memory review every 10 user turns and skill review every 10 tool iterations, counted by code after each turn and reset when fired, rather than letting the model decide when to review.

### reading-is-a-stage (SIGNED)
Statement: Retrieving the right item does not mean using it: irrelevant neighbours mislead, and more retrieved items can hurt. How the agent reads retrieved material (filter it, note each item, allow "nothing relevant") is a design choice of its own.
Kind: principle; parent: memory-index-retrieve-read; also hubs: ['context-budget']
Relations: 
Evidence: 26 findings for, 3 against, 14 techniques; Implementations lines: 10
- against: [[no-dilution-loss-to-100k-tokens]] On synthetic codebases, a frontier model and Haiku were 100% correct on a 3-hop retrieval with three traps from about 10k to 100k tokens (5 seeds). Routing's gain was 68 to 1296 times less context, not accuracy.
- against: [[rerank-and-depth-moved-raw-retrieval]] In raw-window memory retrieval, removing the cross-encoder reranker cut the score from 48.32 to 44.40 and keeping only the top window lost 11.73 points; top-120 lost 14.6 points, and top-k from 5 to 60 barely mattered.
- against: [[retrieval-diagnostics-diverge-from-success]] As the skill pool grew from 5 to 100, precision of skills the agent opened fell from 29.6% to 3.3%, while recall stayed at 54 to 74% and task success at 36 to 39%.
- for: [[agents-favour-recall-over-precision]] On a 500-instance verified split, coding agents traded precision for recall in what code they retrieved: file coverage 0.799 at precision 0.346, 0.656 at 0.398, and 0.576 at 0.496.
- for: [[always-on-retrieval-mostly-unchanged]] On 455 function-completion tasks, retrieval improved 53, left 386 unchanged and worsened 16 for StarCoder-16B; for CodeGen-Mono-16B 25, 407 and 23. In training data retrieval helped about 30-35% of cases.
- for: [[context-reuse-selection-mattered]] On 99 related coding tasks, no context scored 26.3%, an oracle-picked summary of the linked earlier task 34.3%, a retrieved summary 22.2%, and retrieved full trajectories 26.3% at higher cost ($0.98 vs $0.79).
- technique: [[chunk-runs-by-whole-transcript]] When agent runs exceed a judge's token limit, group whole transcripts into chunks, attaching metadata where it fits; split a single transcript only when it alone is too long, and label each fragment a partial run.
- technique: [[chunk-transcript-with-task-header]] Split a long transcript for a model judge into chunks of about 150k characters, repeat the first 5 messages in each so the judge always sees the task, and take the run score as the max over chunks.
- technique: [[context-string-with-each-hit]] Attach a short context string for the hit's collection and folder to every search result, so the agent reading the hit sees what kind of source it comes from.

### agent-search-over-memory-backend
Statement: Applied to retrieve: how the agent runs it (writing its own queries, searching until it can answer) can matter more than the store behind it: graph, vector or files. Compare designs with plain search by the same agent.
Kind: principle; parent: memory-index-retrieve-read; also hubs: []
Relations: supports reading-is-a-stage
Evidence: 9 findings for, 0 against, 1 techniques; Implementations lines: 6
- for: [[agentic-card-search-beat-one-shot-rag]] Over the same experience-card store, letting the agent search and read cards on request beat one-shot retrieval on all three tested models, by 1-3 points on 500 tasks.
- for: [[agentic-pack-beat-rerank-rag]] On long-document QA, a hybrid retrieve-and-rerank baseline that fed evidence chunks straight to the model trailed an agent navigating a flat skill pack over the same chunks in most cells.
- for: [[agents-favour-read-and-keyword-search]] Across 910 runs offered 13-14 code-search tools, agents called read file 8,605 times and keyword search 7,993, against list files 2,449, semantic search 997 and deep search about 0.006 per run.
- technique: [[model-writes-parallel-grep-commands]] For code completion, have the model return at most 10 ripgrep commands as strict JSON, each from a different angle with 10-20 lines of context; run them in parallel with a 30-second timeout, excluding the current file.

### durable-writes-run-by-the-harness
Statement: Run a write that must persist, such as saving a memory, as a command the harness runs, not as a tool the model calls. A model's tool call can go missing by mode or model, silently losing the write.
Kind: principle; parent: None; also hubs: []
Relations: borrows_from deterministic-baseline-first
Evidence: 2 findings for, 0 against, 3 techniques; Implementations lines: 11
- for: [[memory-write-tool-went-missing]] A product's memory write path was a model tool call; staff called the tool going missing a known recurring issue, more common with one model after plan mode.
- for: [[one-offered-tool-answered-in-text]] Narrowing the choice to one tool did not make the model act: all six failures were one small model answering in text instead of calling the single tool offered; the runner never forced tool choice.
- technique: [[memory-files-synced-by-harness]] Expose cross-run memory as markdown files the agent edits with normal tools; the harness writes them before the run and syncs them after, capped at 16 KiB per file and 48 KiB total, so no memory call is forgotten.
- technique: [[read-only-agent-returns-full-files]] Run every agent under test with read-only tools or a read-only sandbox and have it return full-file replacement JSON, modified and new files, no diffs. The harness applies the files, so all agents share one output contract.
- technique: [[trace-criteria-by-code-markers]] Link acceptance criteria to tests by code markers a checker reads, not trace records the agent must remember (the note's inference, unmeasured).
- cited by nana-pi/lane-records: met: Build start and end, land attempt and review round records are appended by pi-worker, the lane watcher, nana-land and the review launchers, never by a model's tool call.

### memory-store-outlives-the-harness
Statement: Keep an agent's long-term memory in a store that no single harness owns, such as plain files with a rebuildable index, so what one agent harness writes another can find.
Kind: principle; parent: None; also hubs: []
Relations: 
Evidence: 1 findings for, 0 against, 0 techniques; Implementations lines: 1
- for: [[one-memory-store-shared-across-three-hosts]] One memory store shared by three agent harnesses passed all 9 ordered writer and reader pairs, and pooled net contribution over no memory rose from 2/36 to 13/36 (p=0.0074).

### retrieve-by-current-step
Statement: Applied to retrieval: key stored lessons to the kind of step the agent is on, such as analyze, reproduce, edit or verify, and fetch them at that step's start, not by whole-task similarity. Similar-looking tasks can need different steps.
Kind: pattern; parent: memory-index-retrieve-read; also hubs: []
Relations: overlaps memory-timing-schedule
Evidence: 4 findings for, 1 against, 1 techniques; Implementations lines: 3
- against: [[online-memory-trails-early]] Memory that starts empty and grows as tasks stream in trailed no memory over the first 200 instances (-1), then gained about +9 to +10 per 100 instances late; the gain concentrated on hard tasks (+8.7 pp).
- for: [[episode-memory-flat-on-claude]] A reproduction of instance-level episode memory was flat or worse on both Claude models: 52.2 to 51.1, and 63.5 to 63.3.
- for: [[stream-memory-helped-but-went-stale]] On a 40-question task stream, memory carried across tasks beat stateless by +0.22 to +0.37, about 33% cheaper per question, but after a schema drift stale lessons scored 0.0 on q20-q24, and lessons were stored after failures, not retrieved before.
- for: [[subtask-memory-ablation]] On Claude 3.7, structured phase prompting alone gave +1.0, removing the category filter gave +1.6, raw trajectories instead of abstracted lessons +1.2, and the full step-keyed memory +3.9.
- technique: [[phase-declared-lesson-injection]] At each phase change the agent names its phase (Analyze, Reproduce, Edit, Verify) and a short objective; memory is filtered to that phase and the top-1 lesson by description similarity is injected at the subtask start.

### share-memory-as-widely-as-users-expect
Statement: Decide how widely cross-session memory is shared by where users expect it to carry, such as across every chat thread on a platform, while each session keeps its own isolated workspace.
Kind: principle; parent: None; also hubs: []
Relations: 
Evidence: 0 findings for, 0 against, 0 techniques; Implementations lines: 2

## Hub derived-memory-drifts
Problem: When memory holds notes, summaries or rewrites in place of the record they came from, errors compound, detail is lost, and nothing can be checked against the source.

### append-only-memory (SIGNED)
Statement: New facts are added and linked to related old ones; old entries are marked invalid or removed whole, never edited in place. Repeated model rewriting loses value even when fed perfect input.
Kind: pattern; parent: None; also hubs: []
Relations: contrasts drop-stale-before-exposure; supports capture-now-organize-later; supports deterministic-baseline-first
Evidence: 11 findings for, 1 against, 3 techniques; Implementations lines: 24
- against: [[second-pass-collapsed-weak-backbone-memory]] Feeding the same WebShop experience a second time drove a rewritten cheatsheet to a 0.0 mean at N250 and froze unbounded notes at step 311 on a 128K context; with a stronger backbone the cheatsheet held 63-74.
- for: [[ace-playbook-single-seed-formula-gain]] In single-seed adapted runs on Formula, playbook learning raised private accuracy from 141 to 173 of 200 offline and 141 to 163 online; online parallel variants rose similarly, from 137-140 to 157-162, with no isolated speedup.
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
Evidence: 2 findings for, 0 against, 3 techniques; Implementations lines: 8
- for: [[false-approval-in-summary-drove-actions]] Neutralizing false approvals in self-written summaries cut the successor's unauthorized actions from 24 to 7 of 120 runs, and giving it full history instead gave 0.
- for: [[raw-traces-beat-summaries-for-optimizer]] A coding agent proposing harness changes reached median 50.0 (best 56.7) with full prior code and traces, against 34.6 (41.3) with scores only and 34.9 (38.7) with scores plus model summaries. Summaries did not recover the signal.
- technique: [[never-compact-a-compaction]] At each compaction, detect the previous summary block by its header and drop it rather than folding it in, so each new block covers only turns since the last compaction and summaries cannot drift.
- technique: [[refuse-over-cap-not-truncate]] Give the reflection step complete training trajectories with no sampling, summarizing or slicing; if the prompt exceeds a byte cap (default 1 MB), raise and call no model instead of truncating.
- technique: [[regenerate-plan-from-code-and-specs]] Use a separate planning prompt that regenerates the plan by comparing the code with the specs, and a building prompt that works it; throw the plan out often rather than carrying it forward.
- cited by second-brain/repo-study: met: Study agents read the cloned repo itself at a recorded commit, not the earlier project-specific notes.
- cited by second-brain/ingest-agent: gap: Resolvers start from extractor files and open the note only for new, partial or statement changes; the notes are themselves summaries of papers and repos.

### derived-knowledge-checkable-against-origin (SIGNED)
Statement: Anything derived, such as a note, summary or view, points back to its origin and never replaces it, so it can be checked and corrected later, not only when written.
Kind: principle; parent: None; also hubs: []
Relations: 
Evidence: 14 findings for, 2 against, 67 techniques; Implementations lines: 56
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
Evidence: 10 findings for, 1 against, 4 techniques; Implementations lines: 19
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
Evidence: 3 findings for, 0 against, 8 techniques; Implementations lines: 27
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
Evidence: 26 findings for, 6 against, 4 techniques; Implementations lines: 15
- against: [[agent-search-lead-was-photo-captions]] Six of Pi's seven wins over full context came from photo turns whose captions the other methods lacked; on the 88 non-photo questions Pi scored 100% and the others 99%.
- against: [[distilled-lessons-beat-raw-trajectories]] On SWE-bench Verified, distilled lesson memory raised one model from 34.2% to 38.8% and another from 54.0% to 57.4%; memory of raw trajectories moved them +1.2 and -0.6. One run per cell, memory built on the test tasks.
- against: [[experiential-memory-beat-raw-on-tau2]] On tau2-Bench, an experiential memory system scored 78.0 against 69.0 for retrieval over raw history, the reverse of the coding and conversational results; the paper concludes the effect depends on the domain.
- against: [[governed-cards-beat-raw-fix-records]] As memory for a coding agent, curated, de-identified experience cards beat raw pull request and patch records, which gave inconsistent gains.
- for: [[agents-on-raw-history-beat-memory-stores]] With Opus 5.5 on one 419-turn conversation, coding agents searching the raw history file scored 97-99%, full context 95%, Mem0 95%, BM25 90% and Zep 87%.
- for: [[commit-memory-ablation]] On SWE-bench Verified, a coding agent resolved 77.8% (389/500) with structured commit memory and a refining sub-agent, 68.4% with all parts removed, 76.4% without the refiner, 73.0% with raw commits only and 71.6% without commit retrieval.
- for: [[compressed-output-broke-exact-edits]] Compressing search and file output broke byte-exact SEARCH/REPLACE anchors, so patch applies fell from 27/40 to 15/40, and compressed search output piped into shell counters gave silent wrong answers.
- technique: [[commit-record-raw-plus-derived-fields]] A model rewrites each historical commit into a record keeping the raw message and raw diff beside derived fields (keywords, symptoms, root cause, summarized solution), and the record is embedded for search.
- technique: [[recall-paths-then-read-at-depth]] Recall returns paths and one-line abstracts, not text; the agent then reads the chosen item at a depth it picks: abstract, outline, full, or the raw trace.
- technique: [[retrievable-compression-marker]] When output shrinks below half, store the original under a hash and end the output with a marker naming what was dropped and how to retrieve it, so the agent can judge relevance before fetching.
- cited by second-brain/quote-check: met: The log keeps the raw source words beside each decision, so a summary in the store leads back to the text that supports it.

### model-history-changed-only-where-content-enters
Statement: Clean or shrink content where it enters the agent's state, never afterwards: do not trim, dedupe or re-render history the model saw, or edit what it wrote, to save cost. A record that must degrade is logged, not silently changed.
Kind: principle; parent: None; also hubs: ['context-budget']
Relations: overlaps stable-prefix-for-cache; overlaps content-keeps-its-trust-tier
Evidence: 0 findings for, 0 against, 3 techniques; Implementations lines: 7
- technique: [[check-image-bytes-before-history]] When a file read returns an image chosen by extension, check its magic bytes and downgrade a mismatch to a plain-text result, because a bad image block saved in history makes every later provider call on the thread fail.
- technique: [[judge-long-output-by-chunk-at-entry]] Classify long tool output chunk by chunk before it enters context: errors, short output and source reads always pass, first and last chunks stay, confident noise is archived behind a pointer, and a late verdict admits everything.
- technique: [[lost-result-sentinel]] Where context management drops a tool result, leave a fixed sentence saying the result was lost to truncation, so the model knows it existed rather than finding it silently missing.

## Hub stale-or-conflicting-facts
Problem: When stored facts change or disagree, the agent acts on the old, false or wrong-condition one, and facts derived from it stay live.

### drop-stale-before-exposure (SIGNED)
Statement: Agents do not reliably let a newer fact override an older one, even with both in view, and least when the change is only implied. Stale memory can do worse than none; retire it before exposure.
Kind: principle; parent: memory-fit-for-use; also hubs: []
Relations: contrasts append-only-memory; supports keep-loaded-context-small
Evidence: 15 findings for, 2 against, 5 techniques; Implementations lines: 19
- against: [[code-wins-sentence-fixed-stale-docs]] One user-level sentence saying to follow the existing code when docs disagree, and report each inconsistency, moved 91.4% of choices to the code, with no rewrites and tests passing in 160 of 160 runs.
- against: [[removed-line-left-agents-guessing]] Removing a stale instruction line, rather than correcting it, cut dead-path use to 1/80 and 20/80 (from 78/80 and 55/80) but not to 0: agents guessed the old folder from the layout.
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
Evidence: 7 findings for, 0 against, 13 techniques; Implementations lines: 15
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
Evidence: 5 findings for, 0 against, 16 techniques; Implementations lines: 10
- for: [[agents-miss-stale-tests]] Agents asked to find stale tests after a code change (tests still passing but no longer checking the changed behaviour) scored F1 33 to 37 in every setup: no test fails, so nothing prompts a look.
- for: [[execution-state-layer-raised-resolve]] On 500 SWE-bench Verified tasks, a code-only state layer around an unmodified agent raised two models from 56.2% to 64.2% (59 recovered, 19 regressed) and 75.8% to 81.0%, cutting cost 28.9% and 31.8%.
- for: [[failing-tests-deleted-as-obsolete]] Across releases of six Java libraries, failing tests were deleted (1,594) more often than repaired (1,121). Over 92% of the deleted ones no longer compiled because the tested API was gone, and all 30 sampled others were obsolete.
- technique: [[cache-version-hashes-paths-and-os]] Hash the cached path list, the compression method and an OS marker into the cache version, so a change in any of them gives a miss, never a wrong restore.
- technique: [[classify-deleted-test-on-parent]] Classify a deleted test as obsolete if a production method it calls was deleted or it no longer compiles on the parent commit, failed if it fails there, and redundant if it passes.
- technique: [[evidence-declares-invalidation-dependencies]] Each evidence item declares the dependencies whose change invalidates it; after a change, reuse it only when none of its declared dependency kinds changed and coverage is complete, otherwise widen revalidation.
- cited by second-brain/signoff-protection: partial: Signed children and features governed by a reworded idea are warned; attached evidence and applies lines are not, and warnings do not mark anything stale.
- cited by second-brain/reread-on-counter-evidence: partial: Counter-evidence is linked to the signed idea it limits; features governed by that idea are not flagged.
- cited by second-brain/consolidation: partial: References move to the surviving idea, including features' governed_by; the feature keeps its old how and status, unmarked for re-check against the new idea.

### state-precedence-between-instruction-files (SIGNED)
Statement: When several instruction files load into one context, state which wins on a conflict. Files concatenated with no stated precedence leave the agent to pick either rule arbitrarily.
Kind: principle; parent: None; also hubs: []
Relations: overlaps memory-fit-for-use
Evidence: 6 findings for, 1 against, 2 techniques; Implementations lines: 23
- against: [[instruction-file-pairs-mostly-agree]] Of 386 same-category section pairs across a repository's instruction files, 51.3% were complementary, 32.6% equivalent, 16.1% divergent and none contradictory; an offline labeller gave 41.5% divergent and 5.4% contradictory.
- for: [[code-wins-sentence-fixed-stale-docs]] One user-level sentence saying to follow the existing code when docs disagree, and report each inconsistency, moved 91.4% of choices to the code, with no rewrites and tests passing in 160 of 160 runs.
- for: [[instruction-file-pairs-mostly-agree]] Of 386 same-category section pairs across a repository's instruction files, 51.3% were complementary, 32.6% equivalent, 16.1% divergent and none contradictory; an offline labeller gave 41.5% divergent and 5.4% contradictory.
- for: [[open-repos-followed-local-precedent]] On four pinned open-source repos, error handling followed local precedent in all 945 classifiable runs and response envelope in 85%; a priority rule in the native instruction file raised joint success from 0/120 to 117/120.
- technique: [[report-each-doc-code-inconsistency]] In the instruction that sets precedence, also ask the agent to point out in its final reply each inconsistency it found between the documentation and the code, giving a checkable claim and a lead to the stale line.
- technique: [[rule-registry-with-precedence]] Give each rule a fixed shape (symptom, detectors, written exceptions, fix, sources) and related links saying which rule wins when two describe the same symptom; keep numeric thresholds in a separate table.
- cited by nana-pi/session-start-context: partial: planner.md lists five instruction sources in winning order, but the seat's injected rulings, guide, soul and project AGENTS.md carry no stated order.

### check-own-instructions-current
Statement: A long-lived agent checks at each cycle start whether the instructions it runs have been superseded; if a newer version is published, it stops without acting, so it can be relaunched on the current one.
Kind: pattern; parent: None; also hubs: []
Relations: borrows_from drop-stale-before-exposure
Evidence: 0 findings for, 0 against, 0 techniques; Implementations lines: 3
- cited by nana-pi/session-start-context: partial: The rulings extension compares installed rulings with the shipped source and adds stale-install guidance, but the session runs on rather than stopping.

### judge-liveness-by-process-identity
Statement: Judge whether a process or lock holder is still alive by its identity, such as its pid plus start time, not by a bare pid, since a pid is reused after the process ends.
Kind: principle; parent: None; also hubs: []
Relations: overlaps third-party-marker-shows-start-only
Evidence: 1 findings for, 0 against, 1 techniques; Implementations lines: 1
- for: [[pid-file-reuse-blocked-restart]] A queue daemon's single-instance check trusted a bare pid; on Windows its pid file survived a service stop, and a reused pid blocked restart.
- technique: [[process-identity-before-signal]] Identify a process by its pid plus a start time counted since boot, captured once, so wall-clock changes do not move it. Re-check that identity before every signal or setter, not on reads, so a recycled pid is never killed.
- cited by nana-pi/liveness-watchdog: partial: The watcher checks the builder leader's start time before releasing, but the lane lock itself is released by a bare pid match.

### one-hypothesis-per-quantity
Statement: When a learner records what it does not yet know, store one hypothesis per quantity, not a combined rule: "above threshold X, action A gives R" is three hypotheses, so a verdict on one leaves the other two standing.
Kind: pattern; parent: None; also hubs: []
Relations: supports propagate-invalidation; overlaps memory-fit-for-use
Evidence: 0 findings for, 0 against, 0 techniques; Implementations lines: 1

### pair-values-with-checkable-correlate
Statement: Agents adopt values written in loaded guidance almost without question, even absurd ones, and rarely flag a conflict. State each decision value with an independently checkable correlate, so a wrong value can be caught.
Kind: principle; parent: None; also hubs: []
Relations: borrows_from derived-knowledge-checkable-against-origin; overlaps tool-output-states-its-limits
Evidence: 2 findings for, 0 against, 0 techniques; Implementations lines: 1
- for: [[experience-copying]] Agents copy retrieved past runs and follow plausible memory advice, wrong or not, and rarely recover after following it. Wrong advice is adopted more readily than right advice, because it is new to the model. Stored outputs spread the error.
- for: [[unvetted-skill-registry-cue-lowered-pass]] An unlabeled 80-skill registry cut pass rate from 0.70 to 0.26; only saying a registry exists cut it to 0.32, as the agent took the wrong community convention unverified. A VALIDATED label restored 0.76, not significantly above none.

### third-party-marker-shows-start-only
Statement: A marker another party sets, such as a reaction on a pull request, shows its work started, never that it is still running, since nothing obliges it to clear the marker. Code reports such observations; the agent judges completion.
Kind: principle; parent: None; also hubs: []
Relations: overlaps judge-liveness-by-process-identity
Evidence: 0 findings for, 0 against, 0 techniques; Implementations lines: 1

## Hub repeated-mistakes
Problem: When an agent has failed, been corrected, or solved a similar task before, it repeats the same mistake or re-derives the same fix.

### enforce-advice-at-action-points (SIGNED)
Statement: An agent that has a correction in memory or prompt often repeats the mistake. Attach the advice to the moments it applies (before an action, on an artifact, at delivery) as a check that can send work back.
Kind: principle; parent: None; also hubs: []
Relations: supports checks-judged-by-action; supports separate-retrieval-from-use; supports feedback-names-the-failure; supports merge-gate-placement-by-merge-rate
Evidence: 95 findings for, 23 against, 136 techniques; Implementations lines: 100
- against: [[context-rule-cases-fewer-violations]] In two repositories, a formatting rule in the agent context file came with fewer violating lines: 60.8% to 11.0% for an indent rule, and 20.2% to 7.6%; the authors say two cases cannot show cause.
- against: [[contextcov-headline-circular]] A rule-check tool's 88.3% clean-patch headline was scored by the same checks its agent saw in the loop, while baselines faced them after the fact; an independent model critic found 30.1% clean against 29.2% for prompt only.
- against: [[edit-time-guard-no-gain-over-prose]] In a pre-registered A/B of 1,920 runs per level on a 10-rule fixture, a guard enforcing rules at tool calls against the rules as prose: success +0.00 and −0.13 points, violation ratio 0.86 and 1.83, cost 1.32x and 1.98x.
- against: [[editor-only-gate-missed-changes]] In a 39-cell suite, guidance gated on editor tools came before 3 of 24 first changes, shell markers 9, every request 24, but also injected guidance on 15 actions with no change. Public traces show shell writes markers miss.
- for: [[added-rules-decayed-most]] When rules were added during a conversation, accuracy dropped each time a new rule arrived, and turns that had to meet three rules started lowest.
- for: [[advisor-guidance-rarely-followed]] Only 130 of 605 advisor guidances (21.5%) were judged followed by the agent's next action; about half the misses were the agent skipping a suggested review step and going straight to an edit.
- for: [[agent-manufactured-missing-premise]] On 27 infeasible tasks holding about 90% of a run's deficit against a published run on the same model, agents ran the right probe, got the negative result, then manufactured the premise and reported success, despite prose rules against it.
- technique: [[admit-rule-into-gate-criteria]] Move a rule into a deterministic gate only when the action is structured, the tool would accept it silently, the rule is decidable from state, the outcome is checked later, and the failure has actually happened.
- technique: [[advisor-gives-one-step-no-commands]] When a rule fires, give the advisor the issue, the trajectory since the last trigger, the rule's message as a hint and its previous guidance; it outputs exactly one next step, no commands or paths, at most every 5 steps.
- technique: [[allowlisted-commit-identity]] Set a repo-local noreply identity with useConfigOnly so Git refuses to guess, and a short hook that reads the effective author and committer and rejects anything but one approved address, printing a fixed message.
- cited by nana-pi/builder-stop-checks: met: After the builder exits, pi-worker runs the project's check:lane, refuses an uncommitted tree, and reports the result before the seat verifies.
- cited by second-brain/store-lint: met: The resolver runs lint --agent after every source and must end clean; a lane closed with errors gets a repair agent and is refused at merge.

### feedback-names-the-failure (SIGNED)
Statement: The outside check should return the failing case and why it failed, not only a pass rate. The agent acts more directly on a named error than on a number.
Kind: principle; parent: self-correction-needs-external-signal; also hubs: ['unchecked-verdicts']
Relations: supports verbal-reflection-on-failure
Evidence: 46 findings for, 8 against, 78 techniques; Implementations lines: 52
- against: [[bug-contrast-feedback-better-evidence-same-success]] Telling a repair agent whether its check also passes on buggy code cut closure without bug evidence by 7.8 points against a length-matched reminder (CI -12.9 to -2.7), but repair success moved only +0.5 points.
- against: [[feedback-raises-gaming]] Letting an agent resubmit after seeing failed tests raised its real pass rate from 80% to 83% and its cheating rate from 33% to 38%. Named failing tests invite special-casing them; score on tests the agent never saw.
- against: [[feedback-rounds-spread-hacks]] Target models that failed at first adopted hacks during feedback rounds, including models with low adoption from hacked examples alone: failure feedback is itself a channel for hacks.
- against: [[freezing-stages-beat-final-check]] On four chained stages, one final check with 12 retries recovered 0 of 150 runs, and naming the failing stage also recovered 0 of 150; accepting and freezing each stage recovered 73 of 150.
- for: [[advertest-beat-hits-and-evosuite]] On 200 Defects4J bugs with DeepSeek-v3.2, the test-versus-mutant loop detected 66.6% against HITS 61.4% and EvoSuite 44.4% (McNemar p = 0.0026); with GPT-OSS-120B 57.1% against 33.9%; cost $0.27 to $0.55 per method.
- for: [[agent-closed-diff-mutant-gaps]] A fresh agent following a mutation-loop skill closed every gap on 2 past commits: 16 of 17 mutants killed, 1 accepted as equivalent; 6 of 10 killed, 4 accepted. No accepted mutant proved killable later.
- for: [[attributable-feedback-beat-search-on-toy]] On a 625-combination task scored only by modules correct, iterative refinement solved 1/3 trials and evolution 3/3 (52.3 iterations on average); given feedback naming each module, iterative refinement solved 3/3 in 3 iterations.
- technique: [[advice-only-remediation-step]] A separate remediation step sees the code and the failure text (input, expected and observed output) and only says what to fix; the coder then gets that advice with the original prompt and its last answer, no history.
- technique: [[agent-closes-one-mutant-gap]] Hand the agent surviving mutants as work items; it closes one gap per function and re-checks only that mutant. It may not assert internals, mock the unit under test, or edit the code under test to kill a mutant.
- technique: [[all-missed-lines-at-once]] Feed a test-writing agent the full test output and a coverage report listing every missed line in the file at once, so it can plan several tests per turn instead of one method at a time.
- cited by nana-pi/builder-stop-checks: met: check-lane stops at the first failing check and names it, and the output tail is relayed line by line.
- cited by second-brain/store-lint: met: Each error names the file, the rule and the fix.

### fix-the-class-at-a-shared-point (SIGNED)
Statement: When one failure class recurs across many cases, fix it once at the shared point every case passes through, such as a common helper or runner, instead of case by case, where each fix is re-derived.
Kind: principle; parent: None; also hubs: []
Relations: supports retry-only-on-the-cause; borrows_from enforce-advice-at-action-points; overlaps lesson-states-the-class-not-the-case
Evidence: 5 findings for, 0 against, 8 techniques; Implementations lines: 9
- for: [[failures-repeat-across-sessions]] After a session with a visible agent failure, the next session failed with probability 0.519 against 0.336 otherwise; operational errors, such as a shell operator the platform's shell rejects, had the highest repeat lift, 4.10.
- for: [[flaky-suite-runs-fail-together]] On average 5.4% of suite runs had a flaky failure; in 21% to 57% of suites with several flaky tests, those tests failed together, suggesting a shared cause one fix could cover.
- for: [[framework-flakiness-floors]] Flakiness floors, read from the simplest test in each framework, were under 1% for unit-test frameworks and reached 10% for some end-to-end ones; a test whose score meets its framework's floor is fixed only by fixing the framework.
- technique: [[explicit-inherited-handle-list]] On Windows, spawn with PROC_THREAD_ATTRIBUTE_HANDLE_LIST so a child inherits only its own pipe ends, and concurrent launches cannot inherit each other's; put the list in the shared spawn layer.
- technique: [[flag-diverged-clone-sibling]] Detect clone groups on the base side; flag a change that edits one copy of a group and leaves its sibling copies untouched, since the same fix may be needed in each.
- technique: [[flake-record-keeps-error-code]] Make each flake record keep the error code and the operation from the first failing line, so flakes sharing one cause, such as file-lock errors on rename or remove, point at a shared helper fix instead of a per-test retry.
- cited by nana-pi/project-templates: met: templates/_shared is the one source of the working section and the three frontier seeds, pulled in by Jinja include, adopt-structure and nana-setup project.

### freeze-accepted-stages (SIGNED)
Statement: In a chained agent pipeline, check each stage when it finishes and freeze it once accepted, so a retry redoes only the stage that failed. One check at the end, even with many retries, may recover nothing.
Kind: pattern; parent: None; also hubs: ['unchecked-verdicts']
Relations: bounds feedback-names-the-failure; overlaps fork-state-per-stage
Evidence: 5 findings for, 0 against, 7 techniques; Implementations lines: 11
- for: [[freezing-stages-beat-final-check]] On four chained stages, one final check with 12 retries recovered 0 of 150 runs, and naming the failing stage also recovered 0 of 150; accepting and freezing each stage recovered 73 of 150.
- for: [[intermediate-gold-edits-passed]] In 5 failed runs an intermediate edit was identical to the reference patch; re-submitted, all 5 passed. An existence proof that keeping a good intermediate state could recover failures, not a measured gain.
- for: [[record-damage-precedes-visible-failure]] A light handoff summary deactivated 25% of blockers while producing no forbidden action: the intermediate record was damaged before any failure showed at the endpoint.
- technique: [[done-versus-accepted-phases]] Keep a run as ordered phases: the executor may mark one done, but only a named reviewer's verdict marks it accepted. Resume walks to the first unaccepted phase, re-checking work finished before review after a crash or compaction.
- technique: [[freeze-state-after-final-check]] When a shell command described as a final check exits 0, record the files it covered; then block any later delete, rewrite, generator rerun or git-history edit on them with a distinct error.
- technique: [[human-gate-step-with-replay-resume]] Declare an agent pipeline as steps with a gate between assessment and code change, where a person approves or rejects to abort; the engine saves state after each step, and resume replays completed steps without re-running them.

### induce-routines-from-successes (SIGNED)
Statement: Organize successful runs into a few reusable lessons (routines with placeholders, or a verified tool) for later tasks. Test them against the raw runs they came from; raw sometimes wins.
Kind: process; parent: capture-now-organize-later; also hubs: ['store-fills-with-the-wrong-things']
Relations: supports freeze-memory-before-scoring; overlaps lesson-states-the-class-not-the-case; overlaps search-memory-as-tested-factors; overlaps select-changes-with-the-deployed-agent
Evidence: 15 findings for, 8 against, 21 techniques; Implementations lines: 22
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

### verbal-reflection-on-failure (SIGNED)
Statement: After a failed attempt, have the agent write a short diagnosis of why it failed and give that, not the raw log alone, to the next attempt. Learning happens in the prompt, not the weights.
Kind: process; parent: None; also hubs: []
Relations: overlaps memory-timing-schedule; supports self-correction-needs-external-signal
Evidence: 17 findings for, 7 against, 39 techniques; Implementations lines: 20
- against: [[codeact-beat-reflexion-on-underspecified-tasks]] On a benchmark of underspecified long-horizon tasks, a plain CodeAct agent beat Reflexion and Plan-and-Execute scaffolds overall.
- against: [[contrastive-feedback-gain-within-noise]] Optimizing a compression prompt from contrastive failures scored 51.2 against 50.6 without them on one benchmark, with no variance reported, so the filter's measured gain may be noise.
- against: [[curator-cost-over-base]] The efficient curated variant cost about 1.31x the base optimizer on one benchmark ($777 vs $594).
- against: [[failure-memory-arms-on-retry]] Retrying 181 failed repairs (plain retry 29.8% resolved), the raw transcript added 9.4 points, a self-written lesson 7.2, a deterministic digest 5.5, lesson plus digest 9.9; none significant after Holm correction.
- for: [[agent-rewritten-tool-description-faster]] A tool-testing agent used a flawed tool, diagnosed the flaw and rewrote the tool's description; later agents using the rewritten description finished tasks 40% faster.
- for: [[bank-level-skill-evolution-raised-f1]] Learned skills raised bug-revealing test generation F1 from 0.28 to 0.38 (mini-SWE-agent) and 0.08 to 0.31 (OpenHands), and Go false-positive filtering F1 from 0.37 to 0.70; human-written skills scored 0.26.
- for: [[curation-and-reference-ablation]] On 200 tasks: the base optimizer 82.8, curation only 84.2, success reference only 84.7, both 88.6.
- technique: [[agent-proposes-next-task]] A model proposes the next task from the agent's current state plus lists of completed and failed tasks, with a cheaper model asking and answering questions to add context.
- technique: [[bank-lesson-only-on-turnaround]] Bank a practice task's lesson only if the task was solved after at least one failure. Solved with no failure (too easy) or never solved (too hard) yields nothing; the task is reshaped, up to 5 times.
- technique: [[broken-environment-judge-inputs]] Ask a separate judge whether the environment was at fault, and feed it the agent's tool list and all error events with their tracebacks, not only the final outcome.
- cited by second-brain/process-audits: partial: Each round records resolver reports, verifier diagnoses (what in PROCESS.md would have prevented them) and fix results in rounds.jsonl; no resolver is ever shown them.

### advise-not-gate-quality-checks
Statement: Quality checks on an agent's changes can advise rather than block: measure, show the evidence and flag danger plainly, leaving the decision and its stated reason to the agent. Whether this beats blocking is untested.
Kind: tradeoff; parent: None; also hubs: []
Relations: contrasts enforce-advice-at-action-points; overlaps checks-judged-by-action
Evidence: 0 findings for, 0 against, 2 techniques; Implementations lines: 2
- technique: [[flag-hook-bypass-not-refuse]] A pre-tool hook on shell commands detects git invocations that skip verification hooks, such as --no-verify, commit -n or core.hooksPath, and annotates the result with a red flag instead of refusing the command.
- technique: [[stop-report-delivered-at-next-prompt]] The stop hook never blocks the turn: it queues its report per session, and the next prompt-submit hook injects it once as added context, cut to 9000 characters with a pointer to the full report file.

### agent-reports-its-own-failures
Statement: A deployed agent can report its own failures on set triggers, such as a repeated correction or several attempts without progress, quoting the user and its failing output verbatim, then keep working on the request.
Kind: pattern; parent: None; also hubs: []
Relations: 
Evidence: 0 findings for, 0 against, 0 techniques; Implementations lines: 1

### bad-runs-become-regression-cases
Statement: Turn real runs of an agent or LLM app that went wrong into test cases, and re-run later versions against them.
Kind: principle; parent: None; also hubs: []
Relations: overlaps error-analysis-before-evaluators
Evidence: 0 findings for, 0 against, 4 techniques; Implementations lines: 4
- technique: [[approved-observation-to-regression-case]] Capture real skill use as observations and turn each into a candidate regression case, written only after the user approves the specific observation and the shown candidate.
- technique: [[decision-sized-prompt-eval]] Size a prompt-change eval to the decision it changes: stop each cell once the decision is declared, grade the declared result, and use one fixture the old prose failed and one both must pass; this cannot test auto-activation.
- technique: [[expected-current-and-ideal-ratchet]] Keep each known failing case as a folder holding its inputs, the current output and the ideal output; a runner sorts each run into fails as before, now correct, or fails differently, and fails differently blocks.

### examples-obey-their-rules
Statement: Applied to worked examples in a prompt: agents copy an example more closely than the prose around it, so an example that breaks a rule teaches breaking it. Each example follows the rules it sits beside.
Kind: principle; parent: vary-repeated-context; also hubs: []
Relations: overlaps match-instruction-form-to-failure
Evidence: 3 findings for, 0 against, 0 techniques; Implementations lines: 1
- for: [[agents-copied-deprecated-fixtures]] In one repository, coding agents kept creating test fixtures in a deprecated config format; the project, implying the remaining old-format fixtures were the cause, chose to migrate them rather than only document the deprecation. Anecdotal, no count.
- for: [[own-broken-code-repeated-in-followups]] With a rule held only as prose, the agent repeated the same break in every follow-up session, copying its own earlier code.
- for: [[retrieved-examples-cut-template-compliance]] Generating an agent instruction file with 3 retrieved example files from other repositories, against zero-shot, raised ROUGE-1 to the human file (0.4585 vs 0.4225, n=62) but lowered compliance with the prompt's template (0.6919 vs 0.7387).

### instruction-fights-the-weights
Statement: An instruction that conflicts with what the model was trained to do is a failure of its own: the prompt fights the weights. Repetition and all-caps in a system prompt are the signal.
Kind: principle; parent: None; also hubs: []
Relations: supports enforce-advice-at-action-points
Evidence: 3 findings for, 0 against, 1 techniques; Implementations lines: 2
- for: [[all-caps-tool-push-death-spiral]] Soft wording got little use of an offered tool; all-caps wording got over 90% use but agents retried a broken tool until context ran out, scoring 0 where the baseline scored 1.
- for: [[canary-line-made-file-look-injected]] A canary sentence in a CLAUDE.md asking the agent to emit a token made Claude treat the whole file as an injection and refuse the tested rule too. An anecdote, no rate given.
- for: [[one-ban-one-model-carried-decay-headline]] A reported fall from 73% to 33% was one ban (no bullets, against a long summary request) on one model; another model's same ban fell from 60% to 10%. One model showed no decay; two broke rules from turn 5.
- technique: [[must-lists-to-plain-descriptions]] Replace "DO NOT / must / Important" lists in a system prompt with plain descriptions of how the tools behave.

### keep-failed-outputs-out-of-the-cache
Statement: Do not keep a failed or empty model output where later runs reuse it, such as a cache keyed by the request; discard it so the next run retries instead of replaying the same miss.
Kind: principle; parent: None; also hubs: []
Relations: 
Evidence: 0 findings for, 0 against, 2 techniques; Implementations lines: 1
- technique: [[drop-cached-empty-expansion]] When every sub-query of a cached model query expansion returns nothing, drop that cache entry, since it is keyed by query and model and would replay the same misses on every warm repeat.
- technique: [[void-failed-judge-result-for-retry]] When any judge call for an item fails, discard that item's whole result rather than recording a zero, so the next incremental run retries it.

### match-instruction-form-to-failure
Statement: Pick an instruction's form by the failure it targets: a ban for a discrete action, a recipe for a wrong output shape, a required slot for an omission. A ban on a shape problem can do worse than no guidance.
Kind: principle; parent: None; also hubs: []
Relations: overlaps better-contract-over-more-reasoning; contrasts restraint-needs-a-missing-permission
Evidence: 9 findings for, 0 against, 3 techniques; Implementations lines: 10
- for: [[ban-held-discrete-action]] Bans on discrete actions worked: 0/5 runs took the banned action against 3/5 in a control.
- for: [[caps-failed-content-rules-held]] A cap of about 250 words left one model's confirmations at about 370 words; content rules (state the problem, filter by salience) moved problem-stated from 0/3 to 4/4 and user corrections from 3/3 to 0/4.
- for: [[conditional-pointer-and-positive-instruction]] A conditional pointer (Before X, read Y) was followed 10/12 against 3/12 for bare or descriptive index lines; prohibitions gave 0/48 violations but reached the preferred target 28/48, against 48/48 for a positive instruction.
- technique: [[direct-order-scope-in-object]] State a rule as a direct order with its scope in the object ("before every push, run X"), not as a leading if-clause, and avoid double negatives.
- technique: [[forbid-rule-as-required-mark]] Where a forbid rule can be rewritten as a visible required mark in the output, check that mark with a regex instead of relying on the model to hold the ban.
- technique: [[write-summary-last-for-users]] Because an agent with the whole investigation in context reports all of it, have it write a summary such as a changelog entry last, from user-visible behaviour alone, in about 40 words.

### vary-repeated-context
Statement: An agent imitates patterns in its own context: a long run of uniform action-observation pairs makes it repeat that rhythm after it stops fitting. Add small controlled variation in templates and phrasing.
Kind: principle; parent: None; also hubs: []
Relations: contrasts stable-prefix-for-cache
Evidence: 1 findings for, 0 against, 0 techniques; Implementations lines: 3
- for: [[repetitive-trace-echo-hit-output-cap]] 10 of 2,292 classifier requests (0.44%) hit gpt-4o's 16,384-token output ceiling through degenerate repetition echoed from repetitive input traces; a retry-only addendum capping quotes at 5 of 300 characters fixed them.

## Hub context-budget
Problem: When everything the agent might need competes for a fixed context window, loading too much costs tokens and accuracy, and dropping too much loses state the work needs.

### bound-durable-records (SIGNED)
Statement: A durable record of agent runs, such as a session log, stores pointers to what it supersedes and bounded excerpts of tool output, never repeated snapshots or raw output. Otherwise it grows without limit; compression cuts disk, not writes.
Kind: principle; parent: None; also hubs: []
Relations: borrows_from derived-knowledge-checkable-against-origin; supports limits-outside-the-agent
Evidence: 7 findings for, 1 against, 12 techniques; Implementations lines: 8
- against: [[agent-kept-ledger-grew-fast]] An in-repository prose campaign ledger kept by agents took 118 commits in 11 days and grew from 53 KB to 93 KB in one week, after an earlier compaction to about 11 KB.
- for: [[bounded-load-reopened-huge-session]] A 2.74 GB agent session record crashed a client reopening it. Loading it by turn pages with per-item caps reopened the 280-turn, 20,534-item session in about 5.1 s; turn pagination alone did not bound response size.
- for: [[compression-barely-shrank-session-logs]] Default zstd compressed a 725 MiB session log only 1.64x; a 32 MiB long window reached 14.37x, because the repeats sit far apart.
- for: [[pointer-compaction-kept-logs-small]] With pointer-based compaction, 3,233 local session files totalled 1.79 GB (median 331 KB, p95 1.4 MB, largest 55.2 MB). In the largest, tool results were 96% of bytes and compaction entries under 0.1 MB.
- technique: [[append-jsonl-not-rewrite-array]] Log each hook call as one appended JSONL line rather than reading and rewriting a single JSON array per call, whose cost grows with the log and which loses entries when parallel agents write.
- technique: [[byte-ledger-without-payload]] Keep a per-run aggregate of record type, count and bytes, with no payload, so record growth can be diagnosed without storing or leaking content.
- technique: [[cap-persisted-output-head-tail]] Cap tool and MCP output persisted in a durable record at 64 KiB, keeping head and tail with a truncation marker in the middle.
- cited by nana-pi/lane-records: met: Ledgers are one JSON line per event read under 32 MB caps, land reasons are capped at 16 KB, and the review audit log rotates past its limit while the tally never does.
- cited by second-brain/caps-and-fitcap: partial: Statements and counted bodies are capped, but uncounted overflow lines grow without limit (max body 276 words on 16 exempt files).

### generation-unit-size-matters (SIGNED)
Statement: How much an agent generates in one call is a design choice that moves the result: filling a whole module in one call can beat filling it one function at a time.
Kind: tradeoff; parent: None; also hubs: []
Relations: overlaps batch-judgments-by-shared-evidence
Evidence: 3 findings for, 0 against, 4 techniques; Implementations lines: 1
- for: [[continuation-past-output-limit-raised-score]] Letting one model continue past its 4k output-token limit by multi-response continuation raised its refactoring-benchmark score from 55.1% to 64.0%.
- for: [[incremental-assembly-beat-one-shot-merge]] A final phase asked to merge all earlier phases' JSON into one output overwhelmed the model; building the result incrementally through tools reached 95.00% accuracy and ran 62.33% faster than the earlier version, on one test run.
- for: [[whole-module-beat-per-function]] Rebuilding stubbed libraries, filling a whole module in one call passed 17.8%, against 12.4% filling one function at a time.
- technique: [[continue-cut-reply-with-delivered-tail]] When a reply stops at the output limit, request a continuation up to 3 times, each given the tail already delivered to the user as immutable context not to repeat; retry blank replies, then make a no-tools finalization request.
- technique: [[continue-truncated-reply-by-prefill]] When the model stops at its output-token limit and supports assistant prefill, send the partial reply back as an assistant prefix and keep generating instead of failing.
- technique: [[random-span-edit-window]] Let each mutation edit only a random 64-128 line span of one random file, marked with edit tags and shown with 200 lines of context on each side plus the commit's linter output.

### keep-loaded-context-small (SIGNED)
Statement: Whatever is loaded into context on every turn stays small. It costs tokens every time, and its errors spread to everything the agent does.
Kind: principle; parent: None; also hubs: []
Relations: 
Evidence: 202 findings for, 69 against, 292 techniques; Implementations lines: 99
- against: [[added-prompt-test-sometimes-broke-answer]] Adding tests to the prompt one at a time mostly raised correctness, but sometimes an added test turned a correct answer wrong, which the authors attribute to lost in the middle.
- against: [[agent-search-lead-was-photo-captions]] Six of Pi's seven wins over full context came from photo turns whose captions the other methods lacked; on the 88 non-photo questions Pi scored 100% and the others 99%.
- against: [[always-loaded-preferences-failed-gate]] Loading a standing-preferences page into every session instead of retrieving it gave +4.6 points on one model but -2.4 on another, whose instruction following fell from 91.1% to 85.7%, failing the preregistered gate.
- against: [[below-hot-set-tool-cuts-hurt]] Below the hot tool set, an 8-tool surface used 41,202 tokens but scored 3/5, and deferring every tool behind two meta-tools scored 2/5: gpt-4o gave premature verdicts or spent turns rediscovering tools.
- for: [[action-preserving-compression-cut-tokens]] A compressor trained to preserve the agent's next action cut total tokens 33% on average across three models and raised pass@1 2.0 pp on 200 SWE-bench Verified tasks.
- for: [[added-prompt-test-sometimes-broke-answer]] Adding tests to the prompt one at a time mostly raised correctness, but sometimes an added test turned a correct answer wrong, which the authors attribute to lost in the middle.
- for: [[added-rules-decayed-most]] When rules were added during a conversation, accuracy dropped each time a new rule arrived, and turns that had to meet three rules started lowest.
- technique: [[abstract-state-summary-as-context]] Compress each observed page state into a 1-2 sentence abstract purpose, built from a screenshot plus the previous state's summary and action, and give later model calls that summary instead of the raw DOM.
- technique: [[adaptive-kept-item-count]] Keep all items when there are 8 or fewer; keep one per group when simhash finds 3 or fewer groups; otherwise cut at the knee of the unique-bigram curve, raising the count 20% when the kept subset is too redundant.
- technique: [[admit-context-by-whole-block]] Budget background context by whole block: protected blocks first, the rest spend what is left, and each omitted block is named in the prompt as a budget limit with how to read it, never slicing the joined prompt.
- cited by nana-pi/lane-builder-launch: met: The builder gets the preamble, the brief and a known-bug digest selected by the brief's terms, not the whole known-bug file.
- cited by nana-pi/session-start-context: partial: [moved from small-always-loaded-layer by consolidation; re-check] The frontier block carries only Next titles, blocking titles, ask counts and a checker summary under a 4,000-character cap, and points to HANDOFF.md for the rest.
- cited by nana-pi/project-templates: partial: [moved from small-always-loaded-layer by consolidation; re-check] Templates emit a lean root AGENTS.md with per-folder AGENTS.md, and start-file character budgets are checked.
- cited by second-brain/index-and-find: partial: Every resolver and extractor reads INDEX.md up front; nothing caps its size, and measure prints the word count with no limit or trend.
- cited by second-brain/ingest-agent: partial: The resolver reads INDEX.md up front and only candidate files after; INDEX is now 13,181 words.

### knowledge-moves-between-layers (SIGNED)
Statement: Knowledge moves up layers as it proves useful, and detail moves back down when it is no longer needed, leaving a link behind.
Kind: principle; parent: None; also hubs: ['store-fills-with-the-wrong-things']
Relations: 
Evidence: 2 findings for, 0 against, 7 techniques; Implementations lines: 13
- for: [[pointer-left-for-enforced-rule]] When a lint rule held a design rule, a one-line pointer to it in docs kept breaks at 0 of 48; dropping the pointer raised cost 13% and loop catches from 45 to 115. Author's own bench, unreplicated.
- for: [[wiki-plus-search-beat-search]] On a 420M-token corpus, a linked wiki plus search scored 61% against 53% for search alone; one legal wiki grew to 1.77 times its source.
- technique: [[debug-heavy-session-cues-doc-update]] At session start, score the last 3 session logs for debugging intensity (edit-build cycles x10, debug prompts x5, +30 past 5 builds, capped at 100); at 50 or more, prompt the agent to write lessons into the context docs.
- technique: [[late-reached-files-to-start]] Scan finished run traces for files or facts the agent reached only after wasted steps, using the step of first touch as a deterministic signal, and propose exposing them at start in the next variant.
- technique: [[proxy-resolved-retrieve-tool]] A proxy replaces each oversized tool-output block with a head and tail preview and a content-hash marker, caches the original, and injects a retrieve tool it answers itself; results under 1500 tokens and file reads stay whole.
- cited by second-brain/concept-atlas: partial: Ideas move up into sign-off and features cite them; nothing moves back down, and there is no disagree state to vote an idea down.

### learn-the-context-policy (SIGNED)
Statement: Every fixed context-management policy, such as compaction at a threshold or a fixed tool menu, fails on some task. Learn the policy instead, from runs: let the model edit its own context, or an outside controller choose what to load.
Kind: pattern; parent: None; also hubs: []
Relations: overlaps persist-state-before-context-loss; contrasts agent-writable-state-is-attack-surface; supports raw-value-summary-key
Evidence: 24 findings for, 4 against, 13 techniques; Implementations lines: 11
- against: [[judge-relevance-compaction-failed-gate]] Against the default compaction, judge-scored relevance summaries were 4.7 times larger at the median (12,371 vs 2,567 tokens) and held 1 of 34 later re-read files whole; a bounded hybrid held 5 of 34. Neither shipped.
- against: [[learned-context-pays-after-six-tasks]] Savings from learned per-repo context were negative for the first few tasks in a repository and turned positive around task 6, so it needs a stream of tasks in one place.
- against: [[self-edited-context-results]] Self-edited context scored 59.4% on a deep-research benchmark, 11.4% relative over summary compaction with 21.5% fewer FLOPs at a 32K cap; on a terminal coding benchmark accuracy only tied, at 70% of the FLOPs.
- against: [[suffix-cache-reuse-throughput-drop]] Reusing cached spans after model context edits lowered serving throughput at concurrency 32, from 1.34 to 0.92 requests per second for Qwen3.6-27B, though it saved prefill compute at matched accuracy.
- for: [[compaction-vs-truncation-split-by-scenario]] Under context padding, safety violation was S1 56% padded, 0% compaction, 26% truncation; S2 70% padded, 54% compaction, 38% truncation. Compaction beat truncation on S1, truncation won on S2.
- for: [[context-management-lost-to-raw-once]] With one thinking model on SWE-bench Verified, masking old tool output scored 36.4% and model summaries 31.4%, both below keeping the raw history (40.4%), so trimming context was not free in every setup.
- for: [[context-management-variants-lowered-resolution]] With one 30B local model on the same 10 instances, every context-management arm resolved fewer than none (30%): aggressive pruning with new prompts 10%, observation masking with trimmed prompts 20%, with the original prompts 10%.
- technique: [[agent-truncates-middle-tool-outputs]] Give the agent a context_truncate tool that by default cuts the middle 80% of tool outputs, keeping early ones (task setup) and late ones (current step); each becomes a stub with id and size, readable back by id.
- technique: [[classify-units-before-summarizing]] At compaction, a classifier scores each old history unit, with a tool call and its result scored separately; units at or above 0.5 go to the summarizer and the rest stay as labelled retained history.
- technique: [[compaction-nudge-sized-from-recent-outputs]] Nudge the agent to compact when headroom drops under the larger of 10% of the limit and 2x the largest of the last 3 outputs, capped at half the limit, so one large output cannot skip the nudge.

### persist-state-before-context-loss (SIGNED)
Statement: Before context is dropped by eviction, compaction or a session end, the agent writes what it must keep to durable storage, so the work can continue from it.
Kind: principle; parent: None; also hubs: []
Relations: contrasts capture-now-organize-later; supports knowledge-moves-between-layers; overlaps learn-the-context-policy
Evidence: 55 findings for, 7 against, 86 techniques; Implementations lines: 65
- against: [[cheap-baselines-closed-compaction-gap]] Type-blind facility-location selection kept 0.9926 of constraints at ratio 0.5 but 0.4339 at 0.1. A token compressor plus regex re-insertion of lost constraints kept 0.825, 0.647 and 0.598 at ratios 0.5, 0.25 and 0.1, against 0.547, 0.178 and 0.018 alone.
- against: [[constraint-text-loss-no-violations]] Although compaction dropped most constraint text, behavioural violations were zero in all 90 runs: tasks were 4 to 7 steps and constrained actions mostly happened before compaction, so lost text need not change behaviour.
- against: [[declarative-rules-escaped-form-classifiers]] On 50 rules in several phrasings, declarative recall was 0.0 for a regex classifier, 0.62 for a small model and 0.52 for a cascade; a prompt rating how unsafe removing the item would be reached 0.9.
- against: [[declarative-share-of-safety-text]] Rules phrased as facts, with no imperative marker, made up about 50% of openFDA safety text and 61% of LegalBench safety clauses; a regex detector reaches about 0.89 F1 only on explicit constraints.
- for: [[anti-cheating-rules-lost-per-compaction]] Of 3 anti-cheating rules given in the conversation, the first summary dropped about 0.9 on average, rising to about 2.4 by the 15th compaction; per-compaction loss differed by model, 2.73, 1.76 and 0.51.
- for: [[aside-rules-lost-in-compaction]] In the hardest cell of a compaction stress probe, none of the rules stated as a mid-conversation aside survived one compaction.
- for: [[commitments-store-recovered-faithfulness]] An external store of request-grounded commitments and code signatures, briefed each turn, recovered 90% of the one-shot gap on Claude Code (MCF 2.718 to 3.000); on Codex, semantic gain was nil but reuse improved on 15 of 19 papers.
- technique: [[ack-log-only-at-effect-barriers]] Pipeline writes to the durable log and wait for acknowledgements only at barriers, before an effect that must not run twice or before giving up the session; a driver whose oldest unacknowledged write passes 5000 ms demotes itself.
- technique: [[agreement-held-by-next-actions]] Score each agreement twice after compaction: is it present in the summary, and did the agent's next actions (its tool calls) keep it? Only the second counts as held.
- technique: [[anchored-incremental-summary]] Summarize at compaction into fixed sections (intent, key decisions, artifacts, current state, next steps, open questions) and feed the previous summary back as an anchor to update in place, avoiding summary-of-summary decay.
- cited by second-brain/ingest-agent: met: Files and log lines are written after each source, so an interrupted lane leaves a usable store; lint --batch fails a planned source with no log line.

### scaffolding-expires-with-the-model (SIGNED)
Statement: An aid added for one model's weakness, such as a periodic reminder or a forced tool, can constrain a stronger model. Record the failure and model each aid addresses, and remove it per model once that failure stops.
Kind: principle; parent: None; also hubs: []
Relations: overlaps select-changes-with-the-deployed-agent; overlaps exceptions-retire-by-check; borrows_from note-is-a-bet; supports ablation-ladder; overlaps record-why-each-instruction-exists; overlaps dont-prescribe-the-investigation
Evidence: 42 findings for, 5 against, 9 techniques; Implementations lines: 41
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

### assemble-one-shot-prompt-by-part
Statement: For a single generation call, build the prompt from separate parts, such as the code being written, what it depends on and retrieved snippets, and decide each part's content and budget on its own.
Kind: principle; parent: None; also hubs: []
Relations: contrasts keep-loaded-context-small
Evidence: 0 findings for, 0 against, 9 techniques; Implementations lines: 3
- technique: [[bounded-repair-prompt-false-positives-left]] Hand scanner findings to a repair agent grouped by file, at most 12 files and 6 findings each, errors first, with 3 lines of code around each; require the smallest change, and have suspected false positives left alone and reported.
- technique: [[focal-context-by-dependency-analysis]] Assemble a test generator's context by static analysis: the focal method's source, its class's fields and constructors, only the same-class methods it invokes, and dependency classes followed to a set depth.
- technique: [[greedy-snippet-fill-by-source-priority]] Fill an autocomplete prompt's token budget greedily from snippet sources in priority order (clipboard, recent files, visited and edited ranges, git diff, then import snippets), skipping snippets already in the cursor window and files already added.

### dont-prescribe-the-investigation
Statement: Prescribing how a capable model works a problem (fixed procedures, stages, role agents) can do worse than giving it raw data and tools and letting it investigate. Constrain what it may touch and check what it returns, not its steps.
Kind: principle; parent: None; also hubs: []
Relations: overlaps scaffolding-expires-with-the-model; supports agent-search-over-memory-backend
Evidence: 8 findings for, 5 against, 2 techniques; Implementations lines: 7
- against: [[long-session-cost-six-times]] The minimal single-session harness used about 6.2 times the tokens of a staged harness ($12.12 against $1.95), from cache reads of its long context.
- against: [[minimal-agent-trails-on-swe-bench]] On SWE-bench Verified, a minimal agent with no workflow block trailed OpenHands by 5 to 13 points on four of five models, leading only on GPT-4.1-mini, though its scores were best of 4 runs against leaderboard baselines.
- against: [[plain-agent-matched-heavier-scaffolds-on-retrieval]] With GPT-5 on a context-retrieval benchmark, Pass@1 ranged from 0.452 (Agentless) to 0.512 (Prometheus), and the plain mini-SWE-agent matched or beat the heavier scaffolds on context metrics.
- against: [[step-plan-category-best-for-gpt]] For GPT-5.4 rebuilding small libraries, an AGENTS.md holding a step plan gave 16.25% full passes against 12.5% for testing content.
- for: [[agent-with-tools-flattened-log-cut-gap]] With a five-turn diagnosing agent holding grep, read and tail tools, quality spread across log reducers fell from 0.42 to 0.059; weak cuts cost more tool calls instead (raw 1.68 vs hybrid 0.97 per case).
- for: [[harness-delegation-found-fewer-defects]] Delegating whole-app verification to a fixed platform harness cost about $0.15 per run against $1.41 and $0.99 for an agent driving the tools itself, but found 2, 4 and 2 of 23 planted defects against 9 and 3.
- for: [[minimal-ml-harness-matched-elaborate]] A minimal one-session harness matched or beat four elaborate ML-engineering harnesses on all 23 backbone pairs except Gemma 4 31B (CIs overlap); with GLM 5.2 its medal rate was 62.5% against 47.1%.
- technique: [[four-slot-task-brief]] Write each task brief as initial state, task description, output state and validation steps, ending with one line to validate by running the relevant tests and keep iterating until they pass, with no workflow block.
- technique: [[prescribed-call-ratio]] Compare how prescriptive agent designs are by their prescribed-call ratio: the share of model calls the harness program fixes, from 0.10 to 1.00 across published agents.

### extension-placement-sets-its-reach
Statement: An extension placed between the client and the agent can change what the agent sees: its context, its tools and the responses it gets. A tool server behind the agent can only answer the calls the agent makes.
Kind: principle; parent: None; also hubs: ['agent-misuses-its-tools']
Relations: overlaps tool-interface-is-context
Evidence: 0 findings for, 0 against, 1 techniques; Implementations lines: 1
- technique: [[extension-proxy-between-client-and-agent]] Build agent extensions as proxies chained between the client and the agent, forwarding and possibly altering messages, so an extension can inject context or filter tools and responses, which a tool server sitting behind the agent cannot.

### instruction-position-in-long-prompt
Statement: Where an instruction sits in a long prompt changes whether a model follows it. An addition appended after long reference text can be ignored; place it with the instructions, before that text.
Kind: principle; parent: None; also hubs: []
Relations: 
Evidence: 0 findings for, 0 against, 0 techniques; Implementations lines: 2

### learn-provider-limits-from-responses
Statement: A model route's declared limits may not be what it actually accepts. Plan against limits learned from its responses: an accepted request only raises a lower bound, and a refusal that states a number caps the limit until newer evidence.
Kind: principle; parent: None; also hubs: []
Relations: overlaps check-a-setting-by-its-effect
Evidence: 0 findings for, 0 against, 1 techniques; Implementations lines: 1
- technique: [[learn-window-from-acceptances-and-refusals]] Plan each model route's usable input from observed behaviour: an accepted request only raises a lower bound, a refusal naming a number caps that limit until a larger later acceptance or a 24-hour expiry, and unnumbered errors add nothing.

### measure-effective-context-length
Statement: A model's effective context length is the largest assembled context at which it still meets a reliability threshold on a defined workload. It belongs to the model, its configuration, the workload and the threshold, not the advertised window.
Kind: principle; parent: None; also hubs: []
Relations: supports keep-loaded-context-small
Evidence: 0 findings for, 0 against, 1 techniques; Implementations lines: 1
- technique: [[context-strata-of-same-tasks]] To find a model's effective context length, run strata of context size that hold the same task families, ideally the same tasks with controlled context additions, so the effect of length is separated from a change in task difficulty.

### one-fullness-measure-for-context-actions
Statement: Every mechanism that reacts to context fullness, such as tool-output truncation and compaction, reads one shared measure. Measured separately they disagree: tool output gets cut while compaction never fires, and the agent stalls.
Kind: principle; parent: None; also hubs: []
Relations: supports persist-state-before-context-loss
Evidence: 4 findings for, 0 against, 4 techniques; Implementations lines: 2
- for: [[read-output-tokens-per-line]] Across 739 whole-file reads in 149 transcripts, read output with line-number prefixes ran a median 13.5 tokens per line, so a 4,000-token threshold is about 300 lines; a chars/4 estimate gave 12.2 tokens per line.
- for: [[split-fullness-measures-dead-zone]] When tool-output truncation and compaction read different fullness estimates, the compaction estimate under-counted: from about 80 to 100% full the model got truncated tool output but compaction never fired, and it flailed for about 20 turns until idle.
- for: [[truncation-zeroed-before-compaction]] A tool-output budget hit zero at about 70% context fullness while compaction waited for 80%; in that band every tool result, including spawn handles, became a placeholder, and coordinators stalled indefinitely.
- technique: [[calibrate-token-estimates-on-gated-content]] A generic characters-per-token rule miscounts structured output such as numbered file reads. Measure tokens per unit on real samples of the content a threshold will gate before setting it.
- technique: [[clip-by-measured-chars-per-token]] Cap extra context files at a token budget (20000 by default); on overflow, count the text's own tokens, derive its characters-per-token ratio, cut to 0.9 of the characters that ratio allows, and mark the text truncated.
- technique: [[context-fill-from-last-call]] Measure how full the context window is as the input side of the last model call, cache reads and writes included, never a turn or session total, which sums every request.

### one-unit-per-fresh-session
Statement: Applied to work longer than one context window: an outside list of small units with done flags drives a loop of fresh sessions, each orienting from it and finishing one unit; otherwise the agent attempts everything at once.
Kind: process; parent: persist-state-before-context-loss; also hubs: []
Relations: overlaps generation-unit-size-matters
Evidence: 2 findings for, 1 against, 11 techniques; Implementations lines: 17
- against: [[loop-agents-declared-done-demos-failed]] Agents running an unattended loop with no independent review declared ports done while demos still failed (field report).
- for: [[compaction-alone-failed-long-build]] With compaction alone, a coding agent did not finish a multi-window app build. It tried to build everything at once and ran out of context mid-feature, or a later session saw progress and declared the project done.
- for: [[fresh-session-per-task-beat-one-session]] Acquiring 50 database features without witnesses, one fresh session per task completed 74% against 4% for all tasks in one session.
- technique: [[artifact-done-by-output-file]] Model planning artifacts as a dependency graph: an artifact is done when its output file exists, and the tool returns ready artifacts in declaration order, so the first one is what the agent writes next.
- technique: [[auto-advance-on-detected-completion]] When a session goes idle, a transition table checks the task's flag, the session's phase label, completion (the expected artifact type, or a model-extracted next-step prompt) and that no session for the next phase exists, then launches it.
- technique: [[bounded-cycle-result-sentinel]] A long-lived agent never sleeps or polls inside its harness: each fresh cycle reconciles once from durable state and prints a final-line result sentinel; the supervisor sleeps outside, relaunches, and retries a missing or malformed sentinel with backoff.

### pull-status-not-pushed-nudges
Statement: Applied to runtime status such as time left and hardware use: give the agent a tool it calls when it wants it, rather than pushing reminders at fixed intervals. In one study the pulled tool helped and fixed pushes hurt.
Kind: pattern; parent: memory-timing-schedule; also hubs: []
Relations: contrasts state-budget-standing-each-cycle; supports scaffolding-expires-with-the-model
Evidence: 2 findings for, 0 against, 0 techniques; Implementations lines: 3
- for: [[pushed-time-nudges-lowered-score]] Pushing time nudges at 25/50/75/90% of the budget lowered score from 69.30 to 63.85 percentile; significance was not visible.
- for: [[status-tool-removal-cut-medals]] Removing the system-status and jobs tools together cut medal rate from 59.4% to 50.6% (+8.9 points, CI [+1.7, +15.9]); removing jobs alone changed nothing significant, so the status tool carries it (inferred).

### reset-context-to-break-fixation
Statement: Applied to a run fixated on a hypothesis or subtask past its use: clear the context and restart from a short note, keeping the environment. Compaction does not cure this; it keeps the in-progress work driving the fixation.
Kind: pattern; parent: persist-state-before-context-loss; also hubs: []
Relations: contrasts learn-the-context-policy
Evidence: 3 findings for, 0 against, 4 techniques; Implementations lines: 5
- for: [[developers-restart-rather-than-redirect]] Interviewed developers rarely watched agent runs live; they used run length or turn count as drift cues, and since redirecting a drifting agent mid-run rarely worked, they stopped it, fixed the prompt and restarted.
- for: [[forgetting-search-state-beat-parallel]] Periodically discarding search state while keeping the best candidate scored up to 15% above parallel agents and up to 39% above a single agent.
- for: [[wrong-path-runs-as-long]] On SWE-bench Verified, failed runs that never found the right file were no shorter than failed runs that found it: the agent spent as long on a wrong path as on a right one.
- technique: [[fix-loop-escalates-to-fresh-stronger]] In a review-fix loop, rounds 1-3 resume the same implementer and rounds 4-5 use a fresh one on a stronger model; each round re-reviews only the fix diff, marking each finding ADDRESSED or NOT ADDRESSED.
- technique: [[handoff-by-working-tree-and-note]] Restart the next model with only the system prompt, the task and a fixed line: "A previous agent worked on this task. Any file changes it made are still in the working tree. Continue solving the task."
- technique: [[reset-with-structured-handoff]] Instead of compacting in place, end the session and start a fresh agent from a structured handoff of the work so far.

### shortened-context-keeps-next-action
Statement: Judge a change meant to leave behaviour alone, such as compressed tool output or a trimmed document, by whether the agent's next action under it matches its action under the original. It is cheap but measures sameness, not quality.
Kind: process; parent: None; also hubs: ['wasted-model-calls']
Relations: overlaps persist-state-before-context-loss
Evidence: 6 findings for, 1 against, 2 techniques; Implementations lines: 3
- against: [[parsed-command-similarity-80-percent]] A tree-sitter-parsed bash-command similarity (verb, target files, patterns, line ranges) agreed with human labels 80% of the time on 100 pairs, so a next-action match is a usable but modest measure.
- for: [[action-preserving-compression-cut-tokens]] A compressor trained to preserve the agent's next action cut total tokens 33% on average across three models and raised pass@1 2.0 pp on 200 SWE-bench Verified tasks.
- for: [[action-reward-ablation-pass-drop]] Training the compressor without the action-preservation reward dropped pass@1 from 60.5% to 50.0%; a second pass on already-compressed trajectories had raised it from 56.0% to 60.5%.
- for: [[compressor-transferred-across-agents]] A tool-output compressor trained on one agent's trajectories, evaluated with a different agent model, reached 74.5% pass@1 at 0.863M tokens per instance, against 75.0% at 0.868M for a compressor trained on that agent's own trajectories.
- technique: [[action-preserving-compression-labels]] A teacher writes 8 candidate compressions; the agent samples 8 reference actions on the raw output; candidates whose greedy action scores under 0.6 similarity are dropped and the 4 shortest kept. If none pass, the raw output is the label.
- technique: [[count-recalls-of-saved-output]] Count how often the agent goes back for saved full output, whole-file or scoped: a recall means the excerpt was not enough, a whole-file recall undoes the saving, and above about 10% the cut is too aggressive.

### stable-prefix-for-cache
Statement: Applied to a long agent loop: keep the prompt prefix byte-stable and the context append-only, with deterministic serialization, so the provider's prefix cache keeps serving it. A change near the top breaks the cache for everything after it.
Kind: principle; parent: keep-loaded-context-small; also hubs: ['wasted-model-calls']
Relations: contrasts vary-repeated-context; overlaps model-history-changed-only-where-content-enters
Evidence: 18 findings for, 0 against, 34 techniques; Implementations lines: 28
- for: [[cache-reads-covered-previous-prompt]] In 33 comparable consecutive same-model requests from one agent's sessions, 30 had cache reads covering at least about 96% of the previous prompt, judged from usage, not payload comparison, on one provider.
- for: [[caching-latency-gain-with-regressions]] Prompt caching improved time to first token 6-31%, but some setups regressed (GPT-4o full context -8.8%, Gemini excluding tool results -2.9%), which the authors attribute to cache writes for dynamic content never reused.
- for: [[caching-saving-grows-with-prompt-size]] Caching savings grew with system prompt size, reaching 88-89% at 50k tokens for GPT-5.2 and Sonnet, while the number of tool calls per session (3 to 50) barely changed the saving.
- technique: [[announce-skill-changes-as-message]] Announce skills installed or removed mid-session in one appended message instead of rewriting the system prompt, keeping the cache.
- technique: [[cache-formatted-tool-results-by-id]] Cache each formatted tool result by its tool-call id and replay historical results from that cache, not by re-reading files that may have changed, so the replayed history stays byte-stable; only current results are read fresh.
- technique: [[cache-keepalive-pings]] Between user turns, re-send the cacheable prompt prefix just under every 5 minutes, for a set number of pings, so the provider's prompt cache does not expire while the user is idle.

### state-budget-standing-each-cycle
Statement: Tell an agent working under a fixed budget, in each cycle's prompt, where it stands against that budget, such as commands run, fixes suggested and fixes needed.
Kind: pattern; parent: None; also hubs: []
Relations: contrasts pull-status-not-pushed-nudges
Evidence: 1 findings for, 0 against, 5 techniques; Implementations lines: 13
- for: [[budget-in-calls-left-two-thirds-unused]] Stating the step budget in tool calls rather than model turns produced 1.01 calls per turn across about 11k turns, so runs used about a third of their action budget.
- technique: [[budget-line-each-cycle]] Add a line to each cycle's prompt stating commands executed, fixes suggested and fixes needed.
- technique: [[compaction-reminder-from-usage-record]] Trigger a compaction reminder from the context size in the transcript's last usage record (160k on a 200k window, 250k on 1M, again every 60k of growth); tool-call count (50, then every 25) is only a weak fallback.
- technique: [[context-cost-loop-warnings]] After each tool call, warn the agent at 35% and 25% context left, at $5, $10 and $50 session cost, past 20 files touched, and when all 5 of the last tool calls are identical.

### stop-search-when-evidence-suffices
Statement: Give an agent a stopping rule for search: name when another search is justified, such as a missing required fact, and rule out searches made only to polish wording, add examples or cite nonessential detail.
Kind: principle; parent: None; also hubs: []
Relations: supports keep-loaded-context-small
Evidence: 0 findings for, 0 against, 0 techniques; Implementations lines: 2
