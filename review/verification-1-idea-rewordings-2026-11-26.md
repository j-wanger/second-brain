# verification/1: governing-idea rewordings and metadata inventory (2026-11-26)
Drafts for the reviewer's review, not applied or filed. Source: sources/owner/2026-11-26-walkthrough-verification-1-outcome-and-done.md (owner answer "Yes"). Signed ideas go through ./sb propose and owner acceptance at the verification theme closeout; unsigned ones are direct statement edits with History then. Signed records are preserved until then.

## agree-done-before-work (unsigned; no direct record, not covered by any agreed bundle)
- Conflict: its statement makes a written maker and checker negotiation the way done is defined; verification/1 requires the outcome, scope and success check to be established before implementation, allows an adequate existing record, and requires no negotiation between two agents or new form.
- Current (36 words): "Applied to defining done: before work starts, the maker proposes what done means and how it will be checked, and the checker reviews it until both agree in writing. The checker then grades against that agreement."
- Draft (40 words): "Applied to defining done: before implementation, establish the outcome, scope, behaviour to keep and how success is checked, from existing records where adequate, then check the result against it. A written maker and checker agreement is one way, not required."
- Display name: "Establish what done means before implementation" (slug kept; current "Maker and checker agree what done means before work starts").
- Path: direct statement edit with History at the theme closeout.

## completeness-query-before-work (signed 2026-11-16T21:24:50.951Z)
- Conflict: its statement prescribes one zero-result query written into the task; verification/1 allows an appropriate inventory, search, structural check or other evidence and says a search returning no old wording proves only what it can detect.
- Current (33 words): "Applied to a change spread over many sites: finding every site is the hard part, so write a query that returns nothing once the change is complete into the task before work starts."
- Draft (40 words): "Applied to a change spread over many sites: finding every site is the hard part, so plan before implementation how completeness will be shown, by an inventory, search or structural check. A zero-result search proves only what it can detect."
- Display name: "Plan how a many-site change will be shown complete" (slug kept; current "Prove a many-site change complete with a query set before work").
- Path: ./sb propose (signed rewording), owner acceptance, pull at the theme closeout.

## surface-unstated-cases-before-done (unsigned; no direct record, not covered by any agreed bundle)
- Conflict: its statement requires listing the unstated inputs and cases for every task; verification/1 asks for consequential unstated cases in proportion to the task and cost of error, with no mandatory prompt or minimum number of cases.
- Current (39 words): "Agents fix a named defect far more often than they notice an unnamed one. List the inputs and cases a task leaves unstated before the work is done; asking the builder to list them helped some models, hurt others."
- Draft (38 words): "Agents fix a named defect far more often than they notice an unnamed one. Look for consequential cases a task leaves unstated, in proportion to its stakes; asking the builder to list them helped some models, hurt others."
- Display name: kept.
- Path: direct statement edit with History at the theme closeout.

## flag-unrequested-changes (unsigned; no direct record, not covered by any agreed bundle)
- Conflict: its statement grades scope deterministically by diff lines outside a declared file set; verification/1 says a predicted file list is neither proof of correct scope nor permission, a necessary change outside it may be justified, and unrelated changes inside it still need scrutiny.
- Current (28 words): "Agents make changes the task did not ask for, such as reverting or reformatting unrelated code. Grade it deterministically by counting diff lines outside the declared file set."
- Draft (37 words): "Agents make changes the task did not ask for, such as reverting or reformatting unrelated code. Comparing the diff with a predicted file set exposes surprises but proves neither scope nor permission; unrelated changes still need justification."
- Display name: kept.
- Path: direct statement edit with History at the theme closeout.

## review-checks-correctness-not-need (signed 2026-11-16T21:24:08.004Z)
- Conflict: its statement says a wrong premise passes every review, a universal claim the evidence (one agent-built tool whose PRs passed four AI reviewers and the gates) does not support and verification/1 bounds; and it locates the premise check at plan time against the owner's intent, where verification/1 checks the work against the request and the project's purpose before implementation, allowing investigation first.
- Current (38 words): "Model reviewers and gates check whether code is correct, not whether it should exist, so a wrong premise passes every review and its tests make it look careful. Check the premise at plan time, against the owner's intent."
- Draft (30 words): "Checks of code correctness can miss whether the work should exist; a wrong premise can pass review and tests. Before implementation, check the work against the request and project purpose."
- Display name: kept.
- Path: ./sb propose (signed rewording), owner acceptance, pull at the theme closeout; its direct record stays intact until then.

## Compatible, unchanged
- Incoming relations from score-each-demand to surface-unstated-cases-before-done and flag-unrequested-changes, and from correctness-before-style-in-review to review-checks-correctness-not-need, are descriptive and compatible.
- Map theme conflict 3 ("done agreed before work [[agree-done-before-work]]") stays compatible: verification/1 still establishes the basis before implementation.

## Metadata inventory (io and relation strings that still state the replaced rule; exact before and after, each before string verified once in its file)

| idea | field | before | after |
|---|---|---|---|
| agree-done-before-work | io.operation | the maker proposes done criteria and how each is checked; the checker reviews until both agree in writing | establish the outcome, scope, behaviour to keep and how success is checked, from existing records where adequate |
| agree-done-before-work | io.output | an agreed contract the checker grades against | an acceptance basis the result is checked against |
| agree-done-before-work | relation why (to completeness-query-before-work) | this one a negotiated contract between two roles | this one the acceptance basis for the task |
| agree-done-before-work | relation why (to checker-sees-intent-not-code) | the contract is written from intent before any code exists | the acceptance basis is grounded in intent |
| completeness-query-before-work | io.operation | write a query that returns nothing once every site is changed, before work starts; run it at the end | plan an inventory, search or structural check before implementation and run it at the end, with checks that kept behaviour survived |
| completeness-query-before-work | io.output | empty result, or the sites still missed | completeness evidence, or the sites the check still finds |
| review-checks-correctness-not-need | relation why (to independent-verifier) | an independent checker still judges only whether the work is right, not whether it is needed | an independent checker may still judge only whether the work is right, not whether it is needed |
| choose-the-work-mode | relation why (to review-checks-correctness-not-need) | since review of the work does not check it | since review of the work may not check it |
| controls-follow-cost-level | relation why (to review-checks-correctness-not-need) | which review of the work does not check | which review of the work may not check |

## Closeout queue (reviewer-accepted 2026-11-26 at 9b87a12b; review/codex-review/verification-1-audit-2026-11-26.md)
- Accepted as queued candidates: the five drafts above (40, 40, 38, 37 and 30 words) and the nine metadata entries in review/verification-1-metadata-2026-11-26.json. Nothing is applied or filed now.
- Signed (./sb propose, owner acceptance, export, pull at the closeout; direct records intact until then): completeness-query-before-work, review-checks-correctness-not-need. Unsigned (direct edits with History at the closeout): agree-done-before-work, surface-unstated-cases-before-done, flag-unrequested-changes.
- Bundle refreshes at the closeout: the choose-the-work-mode and controls-follow-cost-level relation changes change item revisions in the agreed map/1 and map/2 bundles; re-record both with exact reviewed bundle refreshes, policies unchanged and no new approvals invented.

## Closeout note (2026-11-26)
- agree-done-before-work: applied at the closeout as "Applied to defining done: before implementation, establish the outcome, scope, behaviour to keep and how success is checked, from existing records where adequate, then check the result against it. A written maker and checker agreement is optional." (37 words), shortened from the draft above to meet the 250-word body cap; reviewer-accepted; review/verification-closeout-reconciliation-2026-11-26.md section 6.
