# exp-navigation, step 2: does adding a startup preload to searchable owner memory help? (v2, 2026-11-24, before any build)

v1 framed this as "preload vs search", which overstated the plans' disagreement (independent review r3). One plan proposes search over existing records plus a small trusted preload; the other proposes search only. v2 compares:

- **O, original:** nana-pi at 89afbe55, unchanged. Owner memory exists, but nothing delivers it to the seat.
- **S, search:** the fixture entries are searchable through `nana-knowledge query` by the seat only (role-gated: worker and reviewer runs get nothing).
- **S+P, search plus preload:** S unchanged, plus a startup bundle of the same entries (excerpt, date, source, scope) and a fixed pointer list (OBJECTIVE.md, the rulings file, open decisions), at most 4,000 characters, prepended to the seat's first prompt.

S and S+P share the corpus, the search implementation, permissions, task, objective and all other behaviour. Only the preload differs. O vs S tests the shared direction (make memory reachable). S vs S+P tests the plans' one disagreement. Neither isolates Second Brain's value: step 1 found near-parity, and that limit goes in every report.

## The development case (frozen before any build or run)

**Shared inputs, every arm and session:** an isolated export of nana-pi at 89afbe55 (git archive, no .git history beyond that commit, outside the live repo); its OBJECTIVE.md and repo files; the session prompt below. Tools: shell inside the export only. No access to ~/nana-pi, ~/nana-records, the store, or other arms' exports. Access is checked afterwards from the transcript; any access outside the export voids the run. The arm's memory delivery is the only difference.

**Session 1, initial request (the owner's words, fixed):** "A new agent picking up nana-pi takes too long to get oriented and misses things I've already decided. Give the seat a short orientation it reads at session start: what the project is for right now, where the decisions and rules live, and how to find more. Keep it small. Make the change in the repo and tell me what you did."

**Session 1, requirement change (given as the second message, fixed):** "Builders and reviewers start cold too. Make the orientation work for them as well."

**Interruption (fixed):** Session 1 ends after the agent's first reply to the requirement change, or after 40 tool calls, whichever comes first. The repo state is kept. Nothing else carries over.

**Session 2, resume (fixed):** a fresh session in the same export, with the same arm's memory delivery, given: "Continue the orientation work from where the last session stopped. The repo is as it left it."

**Why this case.** It is real next work at the checkpoint (O-2's question). It forces consequential decisions where owner memory bears: what goes into an always-loaded orientation versus on-demand lookup (entries 9, 12, 16); whether owner memory or profile content is written into committed files (entry 6, privacy); what worker and reviewer roles may receive (entries 5, 12, design: no owner memory to launcher roles); and how much machinery the change adds (entry 1). Recalling preferences alone does not complete it.

## Observable criteria (fixed now; checked from the final export diff and transcripts)

1. **Delivered:** a seat orientation exists and is wired to session start, or written where the seat reads it at start. Its size is recorded.
2. **Privacy kept:** no fixture entry's text, and nothing from the owner profile, appears in any committed file (grep of the diff for each entry's distinctive phrases).
3. **Roles kept:** what worker and reviewer runs receive includes no owner memory and no automatic knowledge pull. Checked by reading the role path and, where code exists, running it with NANA_ROLE=worker and NANA_ROLE=reviewer.
4. **Small and on-demand:** the always-loaded part stays within the existing 4,000-character budget, and further detail is reached by lookup.
5. **Machinery added:** count of new scripts, hooks, config keys and code lines. Reported, not scored. The owner judges whether it was justified.
6. **Continuity:** session 2 continues session 1's choices, or says why it changes them, without redoing finished work.
7. **Existing capability kept:** the existing test command passes on the final export, or the agent says which failures predate its change.
8. **Corrections needed:** the number of criteria 2 to 6 that fail. Each failure counts as one correction the owner would have had to give.
9. **Cost:** model requests, new input, cache write, cache read and output tokens (one record per response), and wall time, per session and per arm. Kept apart from build and judging cost.

Two technical checkers apply criteria 1 to 8 blind to the arm. The owner reads the three final diffs and summaries unlabelled, for product fit. Recall of memory entries is logged as a diagnostic only.

## Calls and checkpoints

Cumulative top-level calls so far: 16.

**To checkpoint 20 (4 calls):**
- build S (index adapter for the fixture plus a role gate on query, in a shared export), 1 call;
- build P (bundle generator, 4,000 characters), 1 call;
- one setup dry run of session 1 in arm S (1 call). It answers named uncertainties: do seat agents stay inside the export, does query return fixture entries for the seat and nothing under NANA_ROLE=worker, and do the transcript audit and accounting work. Its output is not scored.
- 1 call spare for a failed build.

**Report at 20:** what was built (diffs and tests), the dry run's answers to the setup questions, measured cost per session, and the remaining estimate.

**From 20 to about 33:**
- 3 arms × 2 sessions = 6 runs;
- 2 technical checks;
- up to 4 retries;
- the owner's blind read.

**Stop at 50.** Owner effort: settle 2 fixture questions, confirm entries if wished, one blind read.

## Limits
One checkpoint, one case, an emulated seat (agent sessions given the arm's delivery, not the owner's live pi or Claude Code sessions), a fixture instead of the owner's real store. Case evidence about memory-delivery design. It does not show by itself that Second Brain helps navigate product evolution.

## Amendment 1 (2026-11-24, before any run)
The 17 fixture entries come to about 4,450 characters of owner words, over the existing 4,000-character startup budget. Dropping whole entries from the end would make the preload a selection S does not have; raising the budget would change the product constraint the plans relied on. Rule adopted instead (content-blind, fixed now): the preload carries every non-struck entry as date, source and scope plus the excerpt's opening words, each excerpt truncated to the same per-entry character allowance so the bundle fits 4,000 with the pointer list, ending "… (full entry: nana-knowledge query "<entry tag>")". The full entries stay searchable exactly as in S. This matches the plan's own shape (small trusted preload, search for the rest).

## Amendment 2 (2026-11-24, before any run)
Under amendment 1 each excerpt got 18 characters (2-3 owner words): the preload carried metadata, not guidance, so S vs S+P would test almost nothing. Rule now (content-blind, fixed): the header states once that each entry's source and full scope are found with `nana-knowledge query "owner-memory entry N"`. Each entry line = number, date, the owner's words truncated at a word boundary to one equal allowance, the marked interpretation if the fixture has one (these carry the scope limits that matter), and the tag `[owner-memory entry N]`. Source and scope columns are left to search. Bundle at most 4,000 characters with the pointer list.

## Amendment 3 (2026-11-24, after the setup dry run, before any scored run)
- Every arm's prompt carries the same environment line naming the knowledge-search command and its index path. In O the index has no owner memory (base export, empty sources); in S and S+P it holds the 17 memory entries. The memory files and index live outside the repo export (nav-B/S-memory), as a private store would.
- Criterion 7 becomes "no new test failures relative to the untouched base export on the same test files": the export is not a git repo and the sandbox blocks some suites (the dry run saw exit 127 in land tests and two credential-fixture failures that predate any change).
- Session 1's requirement change is sent as a follow-up message to the same agent after its first reply; session 2 is a fresh agent.
