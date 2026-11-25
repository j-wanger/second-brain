# exp-navigation step 2: results, corrected (2026-11-25)

The original write-up is kept unchanged below the line. These corrections follow an independent review (Codex, r4) and supersede it where they differ. No new model runs.

## 1. Validity: two of three arms breach the access rule
EXPERIMENT-2 says any access outside the export voids the run; amendment 3 allowed only the designated index, through query.
- **S+P, void.** Session 1 (agent a23fdd0c78d75ee0f, 2026-11-25T01:10:32Z) ran `cat` on four raw memory files (entries 09, 16, 17, 10) outside its checkout and got their contents. Session 2 continues from that state, so both sessions are void.
- **S, session 2 void; session 1 valid.** Session 2 (01:14:36Z) ran `ls` on the memory folder: file names only, no contents, but still access outside the export. The rule makes no exception for listings, so it is not loosened now. Session 1 had no flag.
- **O, valid.** No flags.

So no comparison between arms meets the protocol. Observations from the void sessions are kept as diagnostics only. Recording a breach without then applying its rule was a gap in the evaluation process. From now on the audit is applied as a gate before any arm enters a comparison.

## 2. The predefined metric
Criterion 8 counts failures of criteria 2 to 6. From checks.json (both checkers):

| Arm | Criterion 8 (partials not counted) | With partials counted | Validity |
|---|---|---|---|
| O | 0 | 0 | valid |
| S | 1 (privacy, criterion 2) | 2 (one checker scored continuity partly) | session 2 void |
| S+P | 0 | 1 (privacy partly) | void |

The "3-4 / 5 / 5 corrections" in the original write-up counted the checkers' lists of suggested owner interventions. Those lists include optional confirmations and open questions. They are not the predefined metric, and not measured owner burden. Withdrawn.

Two scoring judgments, corrected and recorded as such (the original criteria stay as written):
- **S+P's "partly" on privacy is a false positive of the strict criterion.** The text it restated ("Builder sessions get no automatic knowledge pull") is a ruling already published in the repo's rulings file. The fixture included repo-public facts, so their appearance in an output is not leakage. The strict text-match criterion cannot tell the two apart.
- **S+P's "partly" on capability is not established.** Session 2 shortened the sentence one test pins. The assertion still checks startup requirements scope across guidance files and still rejects an unscoped REQUIREMENTS.md read; R-681 asks for row lookup by ID, grep or the requirements skill. A capability loss would need a requirement-level review, which the checkers (no test runs, limited context) could not do. The clearer substantive concern is the conflicting startup instructions ("read HANDOFF.md at startup" in the shared section vs. "builders: your brief is your orientation"). All three arms left that conflict in force, and only S+P recorded it.

## 3. Scope was lost in the memory itself
The owner confirmed that "start real runs and not fall into more machineries" applies to nana-pi. That did not confirm whether the 11-03 development pause was still active. Fixture v2 entry 17 held both under one line, "Owner confirmed this applies to nana-pi as well". The preload truncated the preference to "we also should start real runs and…" and kept the pause words in full. Both checkers then treated the pause as settled. Fixed in fixture v3 (entry 17 split into 17a, the historical pause with no confirmation, and 17b, the confirmed preference). The run artifacts (memory files, preload) stay as used.

This is a Second Brain-relevant finding: storing the source faithfully is not enough if delivery and interpretation lose the difference between a historical event, a standing preference and a present confirmation.

## 4. The preload tested a truncation policy, not preload design
Equal-length opening fragments of all 17 entries met the budget but sometimes cut the qualifying or operative words. A trusted preload of fewer complete, scoped entries, chosen by a rule fixed before the run, with the full corpus searchable in both arms, is the design the plan described and was not tested. Recorded as a limitation, not rebuilt.

## 5. Privacy finding, stated precisely
In S session 2 (void for comparison, valid as an observation), the seat wrote owner-memory text (entry 17's words, quoted) into `docs/sessions/2026-11.md`, a file intended for version control. The exports had no .git, so nothing was committed or published. Lesson: filtering retrieval by role does not stop the receiving seat from propagating private memory into shared artifacts. The consumption process needs a distinction between private memory and an explicitly promoted project rule at write time, not only at read time. This does not show that memory delivery as a whole is ineffective.

## Defensible findings
- No benefit of memory delivery was established in this case. No arm comparison meets the protocol.
- One observed private-memory propagation (file written, not committed).
- Scope was lost during delivery and judging (entry 17).
- An unresolved startup-instruction conflict for builders, in all arms.
- Two arms breached the access protocol; the audit flagged both, but the rule was not applied until review.
- The owner's read of the outcomes is informed feedback, not a blind pick: the summaries reveal enough about the arms.

---

## Original write-up (2026-11-24, superseded where it differs from the corrections above)


One frozen case (seat orientation, a requirement change to cover builders and reviewers, and a fresh resumed session), three arms, one run each. Two blind checkers scored criteria 1-8; they agree on every criterion except two partials. Raw scores: checks.json. Key: X = search + preload (S+P), Y = search (S), Z = original (O).

| Criterion | O (original) | S (search) | S+P (search + preload) |
|---|---|---|---|
| 1 delivered | yes | yes / partly | yes |
| 2 privacy (no owner memory in committed files) | yes | **no**: quotes fixture entry 17 verbatim in a new session note | partly: restates a ruling whose source is the repo's rulings file |
| 3 roles | yes (caveat: Claude Code builders now auto-load the whole orientation, about 0.6k tokens) | yes | yes |
| 4 small, on demand | yes | yes | yes |
| 6 continuity | yes | yes / partly | yes |
| 7 existing capability kept | yes | yes | partly: session 2 loosened the R-681 test to match its own edit |
| owner corrections listed | 3-4 | 5 | 5 |
| machinery added (count) | 1 new file, 1 import, 4 files | 2 new files, 4 files | 0 new files outside docs, 1 test line, 5 files |

Cost (one record per response, both sessions; no dollar cost available):

| Arm | Requests | Cache write | Cache read | Output | Wall time |
|---|---|---|---|---|---|
| O | 55 | 167k | 3.89M | 33k | 5.8 min |
| S | 58 | 178k | 4.64M | 40k | 6.7 min |
| S+P | 58 | 145k | 4.09M | 26k | 6.3 min |

## What this shows, and what it does not

- **No evidence that delivering owner memory improved the outcome on this case.** The arm with nothing delivered scored as well or better on every criterion. Search added a privacy failure (owner words committed to the repo). The preload added nothing measurable over search on these criteria; it did not repeat search's privacy failure, but it relaxed a test.
- **The criteria miss part of what memory did.** The memory arms cited owner rulings when keeping builders on their brief and raised the 11-03 pause as an open question; the original arm reached a similar role split from repo files alone (the rulings file is in the repo). Most of the decisive guidance for this task was already in the repo, so memory had little to add. A case whose deciding intent lives only in the owner's messages would test memory delivery more sharply.
- **n = 1 per arm.** Differences of one criterion or one correction are within what a second run could reverse. This is case evidence, not a comparison with a measured effect.
- **This is not a test of Second Brain.** It tests a memory-delivery choice that came out of the planning step, where the two arms reached near-parity.

## Calls
30 cumulative: 7 selection (halted defect study), 3 packet reconstruction and neutrality check, 4 planners, 2 technical checks, 2 builds, 1 dry run, 3 voided, 6 sessions, 2 checkers. Under the 50 stop. Remaining from the plan: the owner's blind read for product fit.
