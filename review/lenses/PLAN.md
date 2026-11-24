# Lens passes over the existing corpus (b177 measurement, b178 removal), 2026-11-23

Owner decision 2026-11-23: re-read the cloned repos with two lenses before any web research; deep-research later, only on what these leave uncovered, after a planted-error test of the verifier on web sources (WebSearch/WebFetch stay denied until the owner lifts them).

Why: the store's evidence is 3,947 evidence+ to 393 evidence- (10:1) and 4,718 technique lines; repos show what was built, rarely whether it worked. Two places in the clones hold what the study notes missed:
- **Measurement lens (b177):** 165 eval, benchmark and results docs (markdown, 3 or more lines carrying numbers) in 47 repos that no study note lists or quotes (review/lenses/measure/docs.txt). Target: findings with numbers and limits.
- **Removal lens (b178):** changelog entries where a team removed, reverted, deprecated or replaced an approach and said why. A keyword filter over 326 changelogs (removal verb + reason word + agent term, minus lint/typo/unused) leaves 166 candidate entries in 32 repos (review/lenses/removal/candidates.tsv); a random sample read by hand was mostly bug fixes. Pilot: one agent over the 166; scale to the looser 929-entry filter only if the pilot yields 10 or more usable items. Target: the map's "Abandoned work" gap and counter-evidence.

## Pipeline (each lens)
1. Study agents (STUDY.md rules: read only, verbatim excerpts) write new items in study-note format to review/lenses/<lens>/out/<repo>.md. Nothing in the store changes.
2. `./sb excerpts` checks every staged excerpt against the cloned file; failing items are dropped, not repaired by hand.
3. Passing items are appended to sources/repos/<repo>.md under "## Items" (numbering continues), and an extraction file holding only the new items is written to extract/<batch>/, so the resolver never sees already-ingested items (no double ingest).
4. Ingest batch (PROCESS.md, main mode), two verifiers (VERIFY.md), vmerge, fixes; `./sb measure` against prior repo batches.

## Predictions (written before any agent runs)
- Measurement: 60 to 150 new findings staged; 85% or more pass the excerpt check; at ingest most attach to existing ideas as evidence (no new ideas needing sign-off); wrong rate within the interval of recent repo batches.
- Removal pilot: 5 to 20 usable items out of 166 (3% to 12%); at least one bears on abandoned work.
- Stop rule: if either lens's excerpt-pass rate falls below 70%, stop and fix the brief before ingesting.

## Staging result (2026-11-23)
- Measurement: 125 items from 27 of 47 repos (prediction 60-150); 9 items flagged by the agents' own excerpt runs and re-copied, so about 93% passed first time (prediction 85% or more); all 125 pass now. Split for size into b177 (63 items, 14 repos) and b179 (62 items, 13 repos).
- Removal pilot: 15 of 166 kept (9%; prediction 5-20), 11 repos, all pass. Meets the 10-item scale-up bar; scale-up to the 929-entry filter waits for b178's verifier wrong rate.
- Appended to the study notes by review/lenses/stage.py; extract/<batch>/ holds only the new items (note_item numbers), so earlier items are not re-resolved.
- Order: b178, then b177, then b179, one resolver at a time in main mode (lanes need worktrees, which the sandbox blocks).

## Outcome (2026-11-23)
- Removal scale-up (796 entries from the looser filter, two agents): 34 kept (4%), batch b180.
- Ingest: 174 items in 4 batches, 0 new ideas; about 108 findings created, others extend existing items or are Implementations lines; 33 holds with store_gaps. All four closed and fixed with 0 lint errors.
- Merged verifier wrong rates: b178 14% [4-40], b177 9% [4-20], b179 17% [9-30], b180 12% [4-29]; recent non-lens batches b165-b169 ran 12-22%. Most wrongs: names or statements dropping a scope qualifier the source gives (a code check for it failed: sources/runs/exp-scope-drop-check.md).
- Predictions: measurement 125 items (60-150 predicted), first-pass excerpt rate about 93% (85%+); removal pilot 15 (5-20); "most attach, no new ideas" held.
- Owner rulings collected in review/lenses/OWNER-QUESTIONS.md.
