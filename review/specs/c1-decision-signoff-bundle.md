# C1: decision sign-off binds to what was there (contract, for review before implementation)

## Objective
Implement owner answer scope-of-decision-signoff = b (2026-11-25, sources/owner/2026-11-25-answer-scope-of-decision-signoff-answered-1df1d9331dae.md): agreeing a decision covers the ideas and evidence filed under it when the owner agreed. Later additions and changed items read "added since you agreed" until an audit passes them. The Python process (scripts/coverage.py, lint governance) and the Atlas compute the same state.

## Context
- Today coverage is dynamic: an agreed decision (current text) covers whatever its ideas/loose lists hold now and evidence attached to those ideas now (coverage.py, template.html stateOf/decOf; parity-tested on 8,806 items).
- Zero decision sign-offs exist (live export 2026-11-25-2), so no legacy bundle has to be invented or migrated.
- What the owner reads is the Atlas page: the statement text, the decision's idea list, and the evidence under each idea, as built from one commit.
- The batch verifier checks source and attachment fidelity of a log line. It does not judge whether a decision's scope or justification still holds.

## Scope
In: the bundle saved with a decision agreement; coverage from the bundle (Python and Atlas); assessed additions recorded by the audit; pull carrying bundles; Atlas labels; tests.
Out: changing who signs what; decision text drift (unchanged: drifted text covers nothing); re-approving a decision's scope by audit; any owner signature created by code; versioning of idea-level or theme-level sign-offs.

## Approach
1. Build. Each item node gets `rev`: sha256 (first 16 hex) of its kind, statement and, for evidence and techniques, its sorted attached_to pairs (to, as). Each decision gets `rev` of its signed text (the existing `statement`). DATA gets `buildCommit` (full hash of the commit the page was built from).
2. Sign (Atlas). Agreeing a decision writes, in the same document as today, `bundle: {v: 1, build: <buildCommit>, built: <date>, decision_rev, items: [{id, kind, rev, via}]}`, where `items` is what the served page shows under the decision at that moment: its ideas and loose ideas (`via: "idea"`/`"loose"`) and every evidence or technique attached to them (`via: <idea slug>`). Withdrawing deletes the document, as now. Reading back decodes it as today.
3. Coverage (Python and Atlas, the same rule). An item with its own record: that record decides (unchanged). Otherwise, let D be its current home decision (unchanged lookup). It is covered by D only if all hold: D's record is agreed with D's current text; the record has a bundle with v 1 and decision_rev equal to D's current rev; the item appears in the bundle with the same id, kind and rev, and its `via` still matches (the idea is still filed under D; the evidence is still attached to the same idea). Then state `agreed` with `covered: D`. Else, if D is agreed (current text) and the item is in D now but fails the bundle match, state `added_since_agreed` (or `changed_since_agreed` when the id is in the bundle with a different rev or via), unless an assessed-addition record (4) matches, in which case `assessed_since_agreed`. A missing bundle, an unknown v, or a decision_rev mismatch: the decision covers nothing, and its page says "agreed without a recorded bundle: agree again to bind it". Never dynamic.
4. Assessed additions. `./sb batch audit B`, only when every check passes, appends to review/assessed-additions.jsonl one row per item that (a) a log line of B created or changed, (b) the merged verdict judged `correct` (not unclear, not wrong-then-repaired unless the final-state check resolved it), and (c) is, at the final target, added or changed since agreement in an agreed decision with a v1 bundle. Row: `{decision, decision_rev, bundle_at, item, kind, rev, via, batch, log_line, audit_commit, audit_at}`. A row counts only while decision_rev, item rev and via still equal the current ones. Decision frontmatter `audit: passes` is not used. Rows never touch agreed.json or the owner database, and the Atlas shows them as "assessed since you agreed (audit B)", not as your agreement.
5. Consumers. Lint feature governance treats `agreed` and `assessed_since_agreed` as eligible, the others not (owner answer b says additions are covered once an audit passes them). Signed-text protection, propose, consolidate stay on direct records. Pull carries the bundle into agreed.json unchanged.

## Constraints
- Bound to the served Atlas content at signing (build commit and per-item rev from that build), never to HEAD at pull time.
- Fail closed: missing, partial or unknown bundle metadata covers nothing; it never falls back to dynamic coverage.
- No audit row from an unrelated batch: the row names the batch, the log line that touched the item, and the revs; a stale row stops counting when any rev moves.
- Unclear verdicts are never promoted.
- No owner record is created or rewritten by code; assessed additions are a separate file.
- Python and Atlas agree item for item (existing parity test, extended).
- Bundle size: a decision's items fit in one database document (largest decision today: count checked at implementation, refused with a message if over 900 KB).

## Success Vision
The owner agrees a decision; every idea and finding visible under it reads agreed. A finding attached next week reads "added since you agreed". After a batch that added it passes its audit, it reads "assessed since you agreed (audit b19x)", distinct from the owner's agreement. Changing the decision's text still voids the whole bundle.

## Exit Criteria
- coverage.py and template.html implement the rule; tests (test_coverage.py) cover: bundle match; added item; changed item rev; moved idea (via changed); evidence re-attached; missing bundle; unknown v; decision_rev mismatch; drift; explicit override; withdrawal; assessed row counted; assessed row stale after a rev change; row from a batch that did not touch the item ignored; unclear never promoted.
- Atlas: agreeing writes the bundle (mock database test), labels render, parity with Python on the real store plus a fixture with a bundle.
- Audit: test_batch.py cases for writing assessed rows only on a fully passing audit, only for items its own lines touched and judged correct.
- lint 0 errors; reviewer re-runs.

## Checkpoints
1. This contract reviewed (now).
2. Build rev and buildCommit plus Python rule and tests; reviewer check.
3. Atlas signing, labels and parity; reviewer check, then publish.
4. Audit assessed rows; then batch A and E1 exercise it.

## Assumptions
- The owner's "next audit run passes them" means a passing `./sb batch audit` of the batch that added or changed the item, not a periodic decision audit; decision-level audits (decisions/*/ audit fields) do not promote items. If the owner meant otherwise, the only change is which record step 4 reads.
- "Filed when you agreed" includes evidence attached to the decision's ideas, as the Atlas shows it under the decision.
- An item removed from a decision since agreement is no longer covered by it (coverage needs the current home and the bundle).
- Idea-level direct sign-offs keep exact-text semantics; this contract does not change them.

## Revisions after review (2026-11-25), as implemented
- Item rev is the full-content hash of the item file (statement, sources, limits, attachments, history), so a change in support with the same sentence voids coverage.
- Bundle validation fails closed on any missing or malformed field: agreement time, build commit (40 hex), build date, decision rev, item list (each exactly {id, kind, rev, via}, ids unique, ideas via idea|loose, others via an idea in the bundle) and fingerprint. An empty item list is valid (a decision with nothing filed). The Atlas checks the fingerprint from the payload itself (synchronous SHA-256), never from a claimed value.
- A receipt names the agreement event (bundle_at) and the bundle fingerprint; a withdrawal or new agreement voids it.
- Promotion needs an explicit decision-fit judgment (VERIFY.md decision-fit lens: fits, scope_unchanged) from both ingest runs, or from the final-state verifier on a change:<path> obligation, and is bound to what that judge saw: the item's rev, home decision, decision rev and placement at that snapshot must equal the current ones. A final "resolved" alone is not a fit judgment. Items whose original judgment was unclear are never promoted. Candidates are every material action (merge included); a material line whose item cannot be identified is reported, not promoted.
- record_assessed runs only after every audit check passes (scripts/completion.py; its one write) and does nothing when no agreed decision holds a valid bundle (the live state).
- The Atlas records a bundle only from a page built from a clean commit (buildCommit); otherwise agreeing a decision is refused with the reason. Pull keeps the bundle exactly as exported.
- The answer mapping (review/answer-applications.json) is frozen to the proposal's id, before and after and to the answer event (answer, time, option wording). The Atlas checks the live q:<id> record; the backend checks the pulled ledger. A direct item record newer than the answer supersedes it. The label is "Rewording accepted in owner answer"; the owner's record keeps the old text.
Tests: test_coverage.py 66, test_assessed.py 9, test_lint_coverage.py 7, test_lint_theme_gate.py 3, test_batch.py 146 (real audit receipt and pull roundtrip cases), test_ingest_one.mjs 14; Atlas checks (C1 bundle parity with coverage.make_bundle, bundle-less and uncommitted-build refusal, replaced payload, answer acceptance live and frozen).
