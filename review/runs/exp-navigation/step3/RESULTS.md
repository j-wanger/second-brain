# Step 3 results (2026-11-25): simplify nana-pi while keeping its ability to learn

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
