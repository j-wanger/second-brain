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
