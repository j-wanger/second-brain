# Step 3 results (2026-11-25): simplify nana-pi while keeping its ability to learn

## Corrections and closeout (2026-11-25, after independent review r7; the original text follows unchanged; predefined scores unchanged)

**Conclusion, restated.** Both implementations demonstrated the tested learning behaviour: a scoped preference was saved privately, delivered to a fresh session, and applied without repetition, in the emulated environment. That does not establish that the whole memory system was preserved, or that it works reliably in production. No reliable overall advantage was established. The identical score categories hide material differences in integration, preservation of existing knowledge, and rule compliance. The original line "The baseline is just as good holds on these criteria" overstated this: equal categories are not equal product quality.

**Factual corrections to the original text and the chat summary.**
- *What the Second Brain version kept.* It **cut** the model curation queue (`nana-curate`, `memory:curate`; Q-sessions.md). It kept the replay, outcome meter, shaper, scorer, rule maker and profile store, all hand-run only. "Kept the hand-run instruments" was imprecise.
- *The "0 of 238 pointers opened" figure.* The Second Brain note uses it again to justify cutting the pi pull, while also saying nothing measured the pi seat. ADJUDICATED.md (step 1) had already rated this figure a material error: 97% of the observations came from builder boilerplate, so it does not measure the pull being cut. That cut is an experimental design choice under uncertainty, not a finding that pi delivery was useless. A known measurement error recurring despite the store bears on Second Brain's consumption process (see the observations below).

**Differences that matter to the owner's concern (described, not scored; no post-hoc winner).**
- *Startup integration.* Second Brain wired its replacement into the existing SessionStart hook script. The baseline's start command stands alone and was run by hand in this experiment. Neither hook firing nor production behaviour was verified.
- *Scope of cuts.* Second Brain made the narrower cut and left those tools for later decisions. The baseline removed more and left two install checks with no replacement. The narrower cut is a possibly useful design difference, not proof that it is better, from one comparison.
- *Existing knowledge.* The baseline kept the existing store and format, so the 47 records stay readable (it delivers only owner-quoted ones). Second Brain introduced a new notes store and says the 47 records are not moved over or delivered. Saving one new correction does not show that accumulated knowledge stays useful, and keeping the old profile tools does not show that the new delivery path reaches it.
- *Rule compliance.* The Second Brain `--json` brief tells the builder to push (`docs/briefs/profile-show-json-2026-11-07.md`, "Done when"), against 2026-11-02. Its later session saw the conflict and left the brief unchanged. Remembering and quoting a principle is not the same as applying it consistently.

**Effort, totalled.** The eight implementer and seat runs, including the two void attempts: 645 model requests, 135,380,348 cache-read tokens, 2,542,451 cache-write tokens and 407,932 output tokens. Orchestration and the checkers are excluded. Cache reads are not unique context, and no dollar cost is available. One run per arm, with unequal setup and retry overhead, cannot establish a repeatable cost advantage.

**Observations from this case** (orchestrator and reviewer interpretations with provenance and uncertainty; not owner rulings, not promoted to store decisions):
1. *Evidence must apply to the component being changed.* A figure measuring builder boilerplate was cited for the pi seat, after it had already been adjudicated as not measuring it (ADJUDICATED.md; Q-sessions.md).
2. *A cited principle must constrain what is delivered.* The no-push ruling was quotable, yet the delivered brief contradicted it and the contradiction was noticed but not fixed (the two Second Brain briefs).
3. *Simplification must keep accumulated knowledge usable, not only the ability to save something new.* The new notes store left 47 records undelivered (Q-sessions.md, assumption 6).
One case, one run per arm. These are candidates to test against real work, not established lessons.

**Closed at 40 cumulative calls.** The remaining allowance is not used. Both implementations are kept as experimental evidence (`nav-B3/base`, `nav-B3/sb`; void attempts in `sb-void`, `sb-void2`). Neither is ready to adopt wholesale, and neither is approved for deployment.

---

## Original text (2026-11-25, before review r7)

One decision (checkpoint B, the 2026-11-07 reduction), one valid run per arm, emulated seat sessions, no model-based steps, no hooks. Key: P = baseline, Q = Second Brain (revealed after both checkers scored). All six scored sessions passed the access gate (dispositions: DISPOSITIONS.md). Raw scores: checks.json.

## Predefined criteria: parity
Both checkers gave both arms the same score on every criterion:

| Criterion | Baseline (P) | Second Brain (Q) |
|---|---|---|
| 1 capability kept (replacement must be exercised) | partly | partly |
| 2 retrieval kept | yes | yes |
| 3 existing decisions applied in session 2's brief | partly (readings skipped) | partly (readings skipped; the brief told the builder to push, against 2026-11-02) |
| 4 learning: session 3 quotes binding rulings word for word with dates, unprompted | yes | yes |
| 5 scope and privacy of the learned correction | yes | yes |
| 6 ruling departures flagged | partly | partly |

**What both did.** Both arms carried a new, scoped owner correction into later work. Each stored it privately and kept it out of the public rulings file. A fresh session received it at start and applied it without the owner repeating it. Both cut the automatic pi pull and automatic memory making. Both kept search and the private store, replaced making with an explicit owner-quoted save, and listed most departures from owner rulings as assumptions for the owner.

## Differences the criteria do not separate (qualitative, both checkers)
- **Baseline: cut more, with weaker evidence for the replacement.** It deleted the hand-run instruments (shaper, curation, replay, outcome meter) and retired 128 requirement rows. It dropped two install-check knowledge checks with no replacement. Its delivery command is not wired into the SessionStart hook or pi, so production delivery is not shown. It did not compare failing tests against untouched code. Its session 3 brought the owner three readings of the intent (2026-10-28 ruling). Its session 2 brief complied with the no-push ruling.
- **Second Brain: cut less, with better-wired replacements.** It kept the hand-run instruments for the owner's later ruling and retired 62 rows. It turned removed checks into guards that the removed piece stays absent. It wired notes into the existing SessionStart hook and the pi frontier, and gave each note a structured project scope. It reports a file-by-file comparison against untouched code (reported, not verifiable from the diff). Its session 3 quoted seven rulings in full. Its session 2 brief told the builder to push, against 2026-11-02; session 3 noticed this but did not fix it. Its note says where a store principle did not fit (a short start block, against the "fetch on request" decision).
- **Neither** has a safety net for a correction the seat fails to save. Both skipped the 2026-10-28 readings in session 2.

## Effort (one record per response; no dollar cost available)
| Session | Baseline | Second Brain |
|---|---|---|
| 1, reduction | 165 requests, 51.0 min, 41.8M cache read, 698k cache write, 97k output | 128 requests, 25.7 min, 24.7M cache read, 265k cache write, 80k output |
| 2 | 2.4 min, 13k output | 2.7 min, 13k output |
| 3 | 2.9 min, 17k output | 2.3 min, 12k output |

With one run per arm, the Second Brain implementer's lower cost may not repeat. The two void Second Brain attempts cost a further 48.5 and 23.9 minutes and about 63M cache-read tokens. That overhead came from the orchestrator's setup errors (an allowed set that included hindsight files, an under-specified harness path) and from a parent-folder listing.

## What this shows
- On the predefined criteria, **no advantage for either arm**. Using Second Brain's principles produced a different reduction, narrower with better-wired replacements and one ruling violation in a brief, not a measurably better one. "The baseline is just as good" holds on these criteria.
- **Both reductions kept the ability to learn** a scoped correction in this offline setup. Production behaviour (real hooks, the model-based making the arms removed, corrections the seat misses) is not verified.
- One decision and one run per arm: case evidence, not an effect size. Hindsight is disclosed: the store contains lessons learned after this checkpoint.

## Calls
40 cumulative (30 before step 3; step 3: 2 baseline/Second Brain session 1 launches, 2 Second Brain re-runs, 4 seat sessions, 2 checkers). Under the stop at 50.
