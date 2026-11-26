# C1: a decision sign-off binds to what was there (as implemented)

## Objective
Implement owner answer scope-of-decision-signoff = b (2026-11-25, sources/owner/2026-11-25-answer-scope-of-decision-signoff-answered-1df1d9331dae.md): agreeing a decision covers the ideas and evidence filed under it when the owner agreed. Later additions and changes read "added since you agreed" or "changed since you agreed" until an audit passes them, and then "assessed since you agreed", which is never the owner's agreement. The process (scripts/coverage.py, lint governance, audit) and the Atlas compute the same state.

## Context
- The earlier rule was dynamic: an agreed decision covered whatever was filed under it at any time. The owner replaced it with b.
- Zero decision sign-offs existed at the change (live export review/atlas-pulls/2026-11-25-2), so nothing migrates and no legacy bundle is invented.
- What the owner reads is the Atlas page built from one commit: the decision text, the ideas filed under it, and the evidence and techniques under each idea.
- The batch verifier judges source and attachment fidelity of a log line; on its own that does not show that an item still serves a decision, so promotion needs a separate decision-fit judgment.

## Scope
In: the bundle saved with a decision agreement; coverage from the bundle in Python and the Atlas; assessed-addition receipts written by a passing audit; the decision-fit judgment in VERIFY.md and the workflow; pull carrying bundles; Atlas labels; tests.
Out: who signs what; decision text drift (unchanged: a drifted decision covers nothing); re-approving a decision's scope by audit; any owner signature created by code; versioning of idea-level or theme-level sign-offs (they keep exact-text semantics).

## Approach
1. Revisions. Each idea, evidence and technique has `rev`: the first 16 hex digits of sha256 of its whole file (statement, sources, limits, attachments, history). Each decision has `rev` of its signed text. The build records `buildCommit` only when the content inputs (concepts, evidence, decisions, hubs, themes, consumption/projects, owner questions, answer mapping, receipts, proposals) are exactly a commit; otherwise it is null.
2. Signing (Atlas). Agreeing a decision writes, in its state record, `bundle: {v: 1, build, built, decision_rev, items: [{id, kind, rev, via}], fp}`: every idea filed under it (via `idea` or `loose`) and every evidence or technique first attached to one of them (via that idea), sorted by id, with `fp` the sha256 prefix of the canonical JSON of the bundle without `fp`. The page computes this with a synchronous SHA-256; scripts/coverage.py make_bundle computes the same, byte for byte (browser test). A page whose buildCommit is null refuses to agree a decision and says why. Withdrawing deletes the record.
3. Validity. A bundle counts only if all hold: `v` is the integer 1; the record has an ISO time; `build` is 40 hex; `built` is a date; `decision_rev` is 16 hex and equals the decision's current rev; `items` is a list (empty is valid) of objects with exactly id, kind, rev, via, unique ids, ideas via idea or loose, others via an idea in the bundle; `fp` matches the payload, recomputed from the payload itself. Anything else covers nothing (never dynamic coverage), and the decision page says the agreement did not record what it covers.
4. Coverage, the same rule in Python and the Atlas. An item's own record decides (explicit override). Otherwise, with D its current home decision agreed with its current text and a valid bundle: covered (`agreed`) if the bundle holds the item with the same kind, rev and via; else `assessed_since_agreed` if a receipt matches; else `changed_since_agreed` (in the bundle with another rev or via) or `added_since_agreed`. An item re-homed to another decision is judged by that decision only.
5. Receipts. `./sb batch audit B` calls completion.record_assessed only after every check passes, and only when some agreed decision holds a valid bundle. Candidates: items created or changed by B's material lines (new, refine, partial, attach, merge) judged by both ingest runs at the review target, and items in the repair's `change:<path>` obligations judged by the final-state verifier at the final target. A candidate qualifies only if it is added or changed since agreement; its line merged `correct` (ingest) or its change obligation was `resolved` (final); every run's row for it carries `fit: {decision, item, verdict: fits, scope_unchanged: true}` at that snapshot; and what that judge saw (item rev, home decision, decision rev, placement, computed at the snapshot) equals the current state. Items whose original line merged unclear are never promoted; material lines whose item cannot be identified are reported. A receipt `{decision, decision_rev, bundle_at, bundle_fp, item, kind, rev, via, batch, stage, key, snapshot, audit_commit, audit_at}` goes to review/assessed-additions.jsonl and counts only while all those values still match (a withdrawal and new agreement changes bundle_at and fp).
6. Consumers. Lint feature governance accepts `agreed` and `assessed_since_agreed`. Signed-text protection, propose, consolidate and build's signed counts stay on direct records. Pull keeps each record's bundle exactly as exported.
7. Answer-accepted rewording (owner answer rerank-blend-not-a-signal = a). review/answer-applications.json freezes the proposal (id, concept, before, after) and the answer event (answer, time, option wording). It applies only while the latest answer event matches (the backend reads the pulled ledger; the Atlas reads the live q:<id> record), the proposal still matches exactly (the build embeds only matching mappings), the owner's own record holds the before text, the file holds the after text, and that record is older than the answer. The owner's record keeps the old text; the Atlas says "Rewording accepted in owner answer". Lint and the Atlas apply the same predicate.

## Constraints
- Bound to the served content at signing (buildCommit and per-item revs from that build), never to HEAD at pull time.
- Fail closed on missing, partial or malformed bundle metadata, receipts or mappings.
- No owner record is created or rewritten by code; receipts and the mapping are separate files.
- An unrelated batch's audit, a static `audit: passes` field or a final "resolved" without a fit judgment never promotes anything.
- Python and the Atlas agree item for item (browser parity check on every built item).

- Recording workflow exception (owner instruction, 2026-11-25, sources/owner/2026-11-25-walkthrough-recording-authorization.md): in the guided walkthrough, the orchestrator may write a decision agreement on the owner's behalf, after the owner explicitly agrees that decision, with the page's record shape `{state, statement, at, bundle}` and the bundle derived from the served build (cross-checked with make_bundle). This later instruction supersedes "no owner record is created by code" for that workflow only; speculative or test agreements stay forbidden. First use: map/1, map/2, map/3 at build ad54d369 (review/atlas-pulls/2026-11-25-3/).

## Success Vision
The owner agrees a decision; everything shown under it reads agreed. A finding attached later reads "added since you agreed"; after the batch that added it passes its audit with both verifiers judging it fits, it reads "assessed since you agreed (audit bN)". Editing the decision text, or changing a covered item's file, takes the coverage away from what changed.

## Exit Criteria
Met at 13f99e29 / build cf089eb2: test_coverage.py (bundle match, addition, content change with the same sentence, re-attachment, ideas/loose move, re-homing, missing, partial, malformed and empty bundles, version True, fingerprint mismatch, drift, override, withdrawal, receipts bound to the agreement event, stale receipts, fit judged under another decision rev or placement, unclear or missing fit, final-stage receipts, unclear originals blocked, answer acceptance and its precedence); test_assessed.py (record_assessed end to end, merge candidates, unidentified lines); test_batch.py (a real ./sb batch audit records no receipt when a check fails and one when it passes; pull keeps bundles); test_lint_coverage.py; Atlas checks (bundle equals make_bundle, bundle-less and uncommitted-build refusal, replaced payload, answer acceptance); the reviewer's independent desktop and phone probe.

## Checkpoints
1. Contract reviewed. 2. Python rule and tests. 3. Atlas signing, labels and parity. 4. Audit receipts. 5. Publication, then the owner-answer batch b191 (E1) runs under these rules.

## Assumptions
- "The next audit run passes them" means a passing `./sb batch audit` of the batch that added or changed the item, with a decision-fit judgment; decision-level audit fields do not promote items.
- "Filed when you agreed" includes evidence and techniques first attached to the decision's ideas, as the Atlas shows them under the decision.
- The live coverage-binding branch is exercised since 2026-11-25 by map/1 to map/3 (owner-authorized recording). Assessed-addition promotion (receipts) has not yet been exercised by a real audit.
