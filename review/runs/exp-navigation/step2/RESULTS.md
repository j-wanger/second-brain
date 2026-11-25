# exp-navigation step 2: results (2026-11-24)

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
