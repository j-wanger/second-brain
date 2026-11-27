# verification/5: governing-idea rewordings and metadata inventory (2026-11-26)
Drafts for the reviewer's review, not applied or filed. Source: sources/owner/2026-11-26-walkthrough-verification-5-when-and-which-version.md (owner answer "Yes"). Reading basis: review/codex-review/verification-5-preread-2026-11-26.json (all 61 filed main texts and annotations: 2 ideas, 8 findings, 51 techniques; four existing local research notes; the approved agent-boundaries/3, /4, /8, agent-memory/5 and harness-engineering/4 main texts; propagate-invalidation with annotations); no primary-study reproduction. Signed ideas go through ./sb propose and owner acceptance at the verification theme closeout; unsigned ones are direct edits with History then. The direct signature of bind-check-to-hash stays intact until then.

## bind-check-to-hash (signed 2026-11-16T03:54:52.751Z)
- Conflict: its statement voids a result on any write and binds it to a byte hash alone; verification/5 binds a result to the checked version and relevant conditions, invalidates only affected evidence (with justified reuse and broader checks when the boundary is uncertain), and says a matching fingerprint alone does not prove the check passed, was trustworthy or used the right conditions.
- Current (33 words): "Hash what was checked before and after the check, and attach the result to that hash. Any write in between voids the result, so a review cannot approve work that changed under it."
- Draft (36 words): "Bind each result to the version and conditions checked. When they change, recheck affected evidence or establish why it still applies; bind the action to the covered target, since a matching fingerprint alone proves no pass."
- Display name: "A check holds only for what it actually checked" (slug kept; current "A check holds only for the exact bytes it saw").
- Path: ./sb propose (signed rewording), owner acceptance, pull at the theme closeout.

## merge-gate-placement-by-merge-rate (unsigned; no direct record, not covered by any agreed bundle)
- Conflict: its name makes merge rate decide where checks sit; verification/5 puts required checks before the action they protect and allows post-merge testing only when no required gate is bypassed, the change stays contained and failures are recoverable, saying a busy merge queue alone is not justification.
- Current (38 words): "Testing every change before merge returns a failure to the writing agent while its context is alive, but serializes merges. At very high merge rates one company dropped the global lock and tests after merge and before deploy."
- Draft (37 words): "Put required checks before the action they protect. Test after merge only when no required gate is bypassed, the change stays contained until checks pass and failures can be recovered; merge rate alone does not justify it." (the high-volume company practice stays in the idea's annotations and History, not the statement)
- Display name: "Place checks before the step that relies on them; merge rate alone does not move them" (slug kept; current "Where to test agent changes depends on the merge rate").
- Path: direct edit with History at the theme closeout.

## Compatible, unchanged
- bind-check-to-hash's relations to quote-bound-judgment and score-decisions-as-made; and merge-gate-placement-by-merge-rate's overlap with parallel-tasks-collide-in-shared-files (both directions) are descriptive and compatible.
- Excluded as archival records, not rewritten: carry-verification-across-changes (merged into propagate-invalidation) and recheck-staleness-under-the-claim (status dropped), each with a relation to bind-check-to-hash.
- No earlier queued verification candidate touches these ideas and fields (checked against the verification/1 to /4 inventories).

## Metadata inventory (exact before and after, each before string verified once in its file)

| idea | field | before | after |
|---|---|---|---|
| bind-check-to-hash | relation (to propagate-invalidation) | type: contrasts, why: "that idea invalidates only what depends on a change, so a result can carry across an unrelated one; this one voids it on any write" | type: overlaps, why: "shared: a result holds only while the evidence it rests on still applies; differs: that idea marks dependent facts stale, this one binds a check to the version and conditions it saw" |
| propagate-invalidation | relation (to bind-check-to-hash) | type: contrasts, why: "that idea voids a result on any write in between; this one invalidates only what depends on the change, so a result can carry across an unrelated change" | type: overlaps, why: "shared: a result holds only while what it rests on still applies; differs: that idea binds a check to the version and conditions it saw, this one marks dependent facts stale" |
| parallel-tasks-collide-in-shared-files | relation why (to bind-check-to-hash) | a clean merge is a new state no branch check saw, so the check must run on the merged commit | a clean merge is a new state no branch check saw, so the combination needs the checks or justified evidence that earlier checks still apply |
| merge-gate-placement-by-merge-rate | relation why (to enforce-advice-at-action-points) | a pre-merge gate is a check at the action point that sends work back to its author | a pre-merge gate is a check at the action point that sends work back to whoever can resolve it |
| enforce-advice-at-action-points | relation why (to merge-gate-placement-by-merge-rate) | a pre-merge gate is a check at the action point that sends work back to its author | a pre-merge gate is a check at the action point that sends work back to whoever can resolve it |
| retry-only-on-the-cause | relation why (to bind-check-to-hash) | a failure belongs to the state it was about; a retry after that state moved acts on a void result | a failure belongs to the state it concerned; before retrying, check whether changes affect the target or evidence |

## Bundle refreshes at the closeout
- decision:agent-memory/5: propagate-invalidation
- decision:harness-engineering/4: retry-only-on-the-cause
- decision:harness-engineering/8: parallel-tasks-collide-in-shared-files
Each listed agreed bundle includes an idea whose revision these candidates would change; re-record it with an exact reviewed bundle refresh at the closeout, its policy unchanged and no new approvals invented. With the earlier queue this makes decision:map/1, decision:map/2, decision:agent-boundaries/5, decision:agent-memory/5, decision:harness-engineering/4, decision:harness-engineering/8.

## Closeout queue (reviewer-accepted 2026-11-26 at dab66858; review/codex-review/verification-5-audit-2026-11-26.md)
- Accepted as unapplied candidates: the two drafts above (36 and 37 words) and the six metadata entries in review/verification-5-metadata-2026-11-26.json.
- Signed (./sb propose, owner acceptance, export, pull at the closeout; direct record intact until then): bind-check-to-hash. Unsigned (direct edit with History at the closeout): merge-gate-placement-by-merge-rate.
- Bundle refreshes at the closeout: decision:agent-memory/5, decision:harness-engineering/4 and decision:harness-engineering/8 from verification/5; with map/1, map/2 and agent-boundaries/5 from earlier decisions, six in total.
