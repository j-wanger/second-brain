# verification/8: governing-idea rewordings and metadata inventory (2026-11-26)
Drafts for the reviewer's review, not applied or filed. Source: sources/owner/2026-11-26-walkthrough-verification-8-dividing-and-routing-work.md (owner answer "Yes"). Reading basis: review/codex-review/verification-8-preread-2026-11-26.json (all 22 filed items, 5 ideas, 8 findings and 9 techniques, with full annotations, plus four existing local research notes and scoped neighbouring reads); not the original studies or runtime experiments. Signed ideas go through ./sb propose and owner acceptance at the verification theme closeout; unsigned ones are direct edits with History then. The direct signature of review-only-the-anomalies stays intact until then.

## small-diffs-for-review (unsigned; no direct record, not covered by any agreed bundle)
- Conflict: its statement makes every change small and single-purpose; verification/8 sizes work by dependencies, complexity, consequences and reviewer capacity, uses size and mix as prompts for a closer look, and requires no universal limit or ban on mixed work.
- Current (29 words): "Review agents catch fewer bugs in larger diffs, in diffs mixing change types, and in bug-fix changes. Keep each change small and single-purpose so review can see its bugs."
- Draft (37 words): "In one study, review agents caught fewer bugs in larger diffs, mixed-type diffs and bug-fix changes. Scope each change coherently for its review; size and mix prompt a closer look or a split, not a fixed limit."
- Display name: "Large or mixed changes can hide bugs from review" (slug kept; current "Review misses more bugs in large or mixed changes").
- Path: direct edit with History at the theme closeout.

## keep-refactors-apart-from-fixes (unsigned; no direct record, not covered by any agreed bundle)
- Conflict: its statement puts all refactoring in its own change and gives a fix pass no code-quality target; verification/8 keeps unrelated cleanup out only where separating helps review, lets a necessary refactor stay, and keeps existing quality requirements on fixes.
- Current (33 words): "Keep refactoring in its own change and give a fix pass no code-quality target; an agent fix pass left structure unchanged at the median and worsened it more often than it improved it."
- Draft (34 words): "Keep unrelated refactoring out of a fix where separating it makes behaviour easier to review. A necessary or closely related refactor may stay with the change, and existing quality requirements still apply to fixes."
- The bounded observation (one study's proprietary code-health score, unchanged at the median after a batch fix pass) stays in the idea's annotations, not its statement.
- Display name: "Keep unrelated refactoring apart from fixes" (slug kept; current "Keep refactoring apart from fixes").
- Path: direct edit with History at the theme closeout.

## review-whole-change-after-slices (unsigned; no direct record, not covered by any agreed bundle)
- Conflict: its statement asks for a review of the assembled change as a whole; verification/8 checks the assembled result for interactions, omissions, migrations and the version used, with a focused integration review and reused still-valid evidence sufficing where they do.
- Current (34 words): "When a change is built and reviewed slice by slice, review the assembled change as a whole before it ships. Every slice passing its own review does not mean the whole change is clean."
- Draft (34 words): "When a change is built and reviewed slice by slice, check the assembled result against the requirements before it ships. Passing slice reviews do not establish the whole; a focused integration review may suffice."
- Display name: "Check the assembled change after its slices pass" (slug kept; current "Review the whole change after the slices pass").
- Path: direct edit with History at the theme closeout.

## review-only-the-anomalies (signed 2026-11-17T12:16:49.844Z)
- Conflict: its statement sends a person only the changes that differ from the expected pattern; verification/8 lets a reliable check clear only cases within its demonstrated coverage, tests it for misses and false flags, routes uncertainty too, broadens review when coverage is uncertain and keeps full review allowed.
- Current (36 words): "When tools make many similar changes cheap, human review becomes the binding cost and reviewers stop reading closely. Check each change against the expected pattern with code, and send a person only the ones that differ."
- Draft (34 words): "When tools make many similar changes cheap, review capacity can constrain throughput. A reliable check can clear changes within its demonstrated coverage and route exceptions or uncertainty to review; reviewing every change stays allowed."
- Display name: "For cheap mass changes, a reliable check can clear the routine ones" (slug kept; current "For cheap mass changes, people review only the anomalies").
- Path: ./sb propose (signed rewording), owner acceptance, pull at the theme closeout.

## budget-risk-factors-per-task (unsigned; no direct record, not covered by any agreed bundle; loose in verification/8)
- Conflict: its statement caps how many risk factors one task combines; verification/8 uses risk factors to prompt a closer look, with no universal numeric limit, and keeps clear responsibility for the overall outcome.
- Current (29 words): "Count the risk factors a task carries, such as agent-written code, handoffs and hard features, and cap how many one task combines. Give risky work a single end-to-end owner."
- Draft (34 words): "Consider the risk factors a task carries, such as agent-written code, handoffs and hard features, as a prompt to divide it or review it more closely. Keep one party responsible for the whole outcome."
- Display name: "Consider a task's risk factors when dividing and reviewing it" (slug kept; current "Cap how many risk factors one task combines").
- Path: direct edit with History at the theme closeout.

## Inspected, not adopted
- show-machine-fix-to-who-acts (unsigned; review-surface policy, pending): its statement shows a machine-made fix only to the party who will act on it. verification/8 lets an optional proposed fix go chiefly to its implementer but requires that a reviewer receive it when needed to assess the result; the idea's statement is not reworded here and its policy is not adopted. Only its relation reason to review-only-the-anomalies is a descriptive metadata candidate below, kept in step with the reciprocal one.

## Compatible, unchanged
- small-diffs-for-review's relation to run-the-change-to-verify, budget-risk-factors-per-task's relation to small-diffs-for-review, review-only-the-anomalies's relation to deterministic-baseline-first, and the incoming relation from shape-review-queue-for-reviewer-state are descriptive and compatible. The paired relations between small-shards-localize-failures (signed; its own pending policy not adopted here) and small-diffs-for-review and keep-refactors-apart-from-fixes are relation-only qualification candidates below.
- Archival records: none of the concept files referencing these ideas is dropped, demoted or merged, so none is excluded.
- No idea-and-field pair here duplicates the verification/1 to /7 inventories; controls-follow-cost-level's queued verification/1 entry is a different field (its relation to review-checks-correctness-not-need).

## Metadata inventory (exact before and after, each before string verified once in its file)

| idea | field | before | after |
|---|---|---|---|
| keep-refactors-apart-from-fixes | relation why (to passing-code-still-erodes) | so structure needs its own tracked change | so structure work may need its own tracked change |
| review-only-the-anomalies | relation why (to show-machine-fix-to-who-acts) | this one sends people only the changes that differ from a pattern | this one lets a reliable check clear in-coverage changes and routes exceptions to people |
| show-machine-fix-to-who-acts | relation why (to review-only-the-anomalies) | that one sends people only the changes that differ from a pattern | that one lets a reliable check clear in-coverage changes and routes exceptions to people |
| review-only-the-anomalies | relation why (to fixed-boundary-over-approvals) | here code checks each change against the expected pattern and a person reads what differs | here a reliable check clears in-coverage changes and a person reads the exceptions and uncertain cases |
| fixed-boundary-over-approvals | relation why (to review-only-the-anomalies) | there code clears expected changes and a person reads only the anomalies | there a reliable check clears in-coverage changes and a person reads the exceptions and uncertain cases |
| controls-follow-cost-level | relation why (to budget-risk-factors-per-task) | that caps the risk factors one task combines | that considers the risk factors one task combines when deciding its division and review |
| controls-follow-cost-level | relation why (to review-only-the-anomalies) | human attention goes to anomalies, not routine changes | human attention goes to exceptions and uncertain cases, while a reliable check clears routine ones within its coverage |
| small-shards-localize-failures | relation why (to keep-refactors-apart-from-fixes) | shared: both split a change by part; differs: that one splits by kind of work, refactor against fix | shared: both can split a change by part; differs: that one separates unrelated refactoring from a fix where that helps review |
| small-shards-localize-failures | relation why (to small-diffs-for-review) | shared: split a large change into small parts; | shared: a large change can be split into smaller parts where that helps; |
| small-diffs-for-review | relation why (to small-shards-localize-failures) | shared: split a large change into small parts; | shared: a large change can be split into smaller parts where that helps; |
| keep-refactors-apart-from-fixes | relation why (to small-shards-localize-failures) | shared: both split a change by part; differs: this splits by kind of work, refactor against fix, | shared: both can split a change by part; differs: this separates unrelated refactoring from a fix where that helps review, |

## Bundle refreshes at the closeout
- decision:agent-boundaries/3: fixed-boundary-over-approvals (new)
- decision:map/2: controls-follow-cost-level (already queued)
Each listed agreed bundle includes an idea whose revision these candidates would change; re-record it with an exact reviewed bundle refresh at the closeout, its policy unchanged and no new approvals invented.

## Closeout queue (reviewer-accepted 2026-11-26 at 19d686ff; review/codex-review/verification-8-audit-2026-11-26.md)
- Accepted as unapplied candidates: the five drafts above (37, 34, 34, 34 and 34 words), with their display names, and the eleven metadata entries in review/verification-8-metadata-2026-11-26.json.
- Signed (./sb propose, owner acceptance, export, pull at the closeout; direct record intact until then): review-only-the-anomalies; the relation-only candidates on controls-follow-cost-level, fixed-boundary-over-approvals and small-shards-localize-failures go with their signed records at the closeout. Unsigned (direct edit with History at the closeout): small-diffs-for-review, keep-refactors-apart-from-fixes, review-whole-change-after-slices, budget-risk-factors-per-task, and the show-machine-fix-to-who-acts relation reason.
- Bundle refreshes: decision:agent-boundaries/3 new from verification/8; decision:map/2 already queued; nine queued in total with map/1, agent-boundaries/4, agent-boundaries/5, agent-memory/5, context-engineering/3, harness-engineering/4 and harness-engineering/8.
