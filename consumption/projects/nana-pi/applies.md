# nana-pi

Jake's shared toolkit for running coding agents on pi (aliases: nana pi, the toolkit, the seat): the seat (orchestrating session), builder and reviewer lanes, CI and land gates, setup and templates; frozen 2026-11-15 and separate from na-na.

- checkpoint-at-milestones: seat HANDOFF plus mandatory read on resume already does this; the GCC source says nothing new for the seat.
- drop-stale-before-exposure: seat briefs and HANDOFF lines contradicted by older memory; curate rather than ask the agent to resolve (inferred, plain recall may matter more; about a day for a probe). Edge moved here from na-na in b2: the seat is nana-pi's.
- short-id-aliasing: seat briefs and report-claim checkers that cite records (proposed; under an hour). Edge moved here from na-na in b2: the seat is nana-pi's.
- small-always-loaded-layer: start-file budget (FRAMEWORK section 8).
- append-only-memory: any seat lessons store keeps raw records (review findings, failing runs) as the source of truth; add and delete allowed, no LLM rewrite of existing entries (from the memory-collapse study).
- memory-fit-for-use: deterministic brief/HANDOFF check that flags two lines setting the same named setting to different values (a static conflict) (from MemConflict; inferred, untested).
- quote-bound-judgment: seat-preflight report checker: every LLM-judged claim carries verbatim quotes that code finds in the cited evidence before the verdict counts (from TellOnce; about half a day).
- grader-surfaces-uncertainty: four-state verdicts (pass, fail, not_applicable, unknown) for every preflight check; unknown never clears a fail (from TellOnce).
- audit-judge-against-humans: each new preflight rule gets compliant, violating and not-applicable fixtures and is activated only when it gets all right (from TellOnce; about a day; once there are more than a handful of rules).
- memory-fit-for-use: skill shadowing: a reused brief or template section that worked earlier may not fit a changed goal; seat-preflight intent check is the counter (from the always-on survey).
- experience-copying: wrong text in a brief acts like conflicting memory, adopted at step one and rarely recovered; check briefs before launch rather than correct builders later (from the Compliance Trap; supports seat-preflight; inferred, web agents only).
- selective-repair: any curation, deletion or tombstone pass gets a pinned list of required benign entries that must survive, checked by string or ID (from MemSecBench; one fixture).
- bind-check-to-hash: extend the seat-preflight stamp on brief bytes to the land step: fingerprint the staged diff before and after review; any write in between voids it (from Ouroboros; about half a day).
- deterministic-baseline-first: cheap deterministic checks (syntax, hermetic tests, size) run before any paid reviewer; matches the ~$0.75 independent brief check (from Ouroboros).
- judges-favor-own-output: add builder and largerBuilder vs reviewer to the lineageWarnings pairs in roster-roles.mjs so same-lineage review warns at launch (from the self-recognition paper; about five lines).
- grader-surfaces-uncertainty: an unparseable review verdict must be a named "no verdict" that blocks, never a skipped row; check against the recorded incident (from the self-recognition paper).
- check-the-scoring-instrument: keep "unread" verdicts as their own count, gated as failed but never counted as a failed review; report read fraction per reviewer model; keep both flake-rerun attempts (from Silent Instrument Errors; about 10 lines).
- replay-fidelity-check: before a lost-round replay, confirm it reproduces the recorded outcome on one control lane (from Silent Instrument Errors; minutes).
- grader-surfaces-uncertainty: exact-name checks (verdict parsing, roster slots, CI leg names) refuse unknown names instead of falling to a default (from Silent Instrument Errors; inferred).
- lint-changed-lines-only: a settle/Stop hook running the launcher's deterministic checks once, on changed lines only, is the nearest precedent for fast checks when a builder stops; nana-pi has no settle hook today.
- pointer-left-for-enforced-rule: when a ruling is moved into a check, shrink its text to a pointer naming the check rather than deleting it.
- sort-rules-by-checker: tag rulings and seat bullets into the five buckets; counting goes to a script, process rules cannot be checked on code.
- per-edit-judge-mostly-false-blocks: keep the no-LLM-judge-at-a-gate rule; at 26% edit precision three blocks in four waste a repair turn.
- rule-file-layout-no-effect: stop spending lanes on rule-file layout for adherence; cut rule text only for token cost, and move must-hold rules into launch or turn-end guards.
- preregister-runs-keep-failures: count "no verdict" from a reviewer as its own outcome with a rate, apart from a parse crash or a block.
- rival-skill-diverts-use: delete overlapping user-scope skills and keep pack names distinct; personal-scope pack skills hide same-name project skills; move no must-hold rule into a skill.
- score-each-demand: when replaying lost rounds, score whether the specific agreement held, not whether the lane passed.
- answers-code-reads-go-through-typed-tools: the reviewer verdict is parsed from prose by regex (readVerdict); a submit_verdict tool call with an enum, or a schema for the Claude reviewer, would remove the unparseable-verdict failure.
- scaffolding-expires-with-the-model: give each always-on rule and hook a provenance line (failure fixed, model seen on) and remove one at a time on real lanes, gated per roster slot, with an escape switch.
- hand-notes-hold-what-rarely-changes: docs/code-map.md (5,025 lines, changed in 905 of 3,816 commits) is the atlas to avoid; render it in memory, keep AGENTS.md Layout coarse with invariants as absences, and check that every named path exists.
- hybrid-retrieval: give the knowledge lookup trial a plain rg arm over the same roots on 5-10 real seat lookups; if rg ties, nana-knowledge becomes a cut candidate.
- rerun-failures-on-same-code: rerun only the failed jobs of a red main leg once, record it visibly, and keep a per-file record that flags a file's first flake or a jump in its rate with the lands since it was last clean; rerun-once alone hides an intermittent regression often (inferred).
- flaky-tests-are-common: flakiness tracks test size; shrink process-spawning and timing tests to in-process calls with an injected clock and spawner (inferred from the size result).
