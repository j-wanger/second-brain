# review-surface/1: governing-idea rewordings and metadata inventory (2026-11-27)
Drafts for the reviewer's review, not applied or filed. Source: sources/owner/2026-11-27-walkthrough-review-surface-1-review-evidence.md (owner answer "Yes"). The eight filed items are the bundle in review/codex-review/review-surface-1-preread-2026-11-27.json; none has a direct record (no signed or READ record), so each change is a direct edit with History at the review-surface theme closeout. No agreed decision's bundle holds any of these items, so no unchanged-policy bundle refresh follows; the only citation of review-surface/1's old title outside it was in review-surface/2 (pending, no Atlas record), updated citation only. Source filings under sources/web/ are not edited: their decision annotations are historical filing rationale, superseded for review-surface/1 by the approved text and the item annotations below.
Counts: 3 statement drafts, each with a display name, and 13 typed metadata entries, one of them the name-only change for explanations-helped-only-when-checking-cheaper (statement unchanged).
Body caps simulated with scripts/store.Doc on the composed files: concepts/show-checkable-evidence-not-explanations.md 168/250; evidence/explanations-helped-only-when-checking-cheaper.md 72/150; evidence/explanations-raised-acceptance-regardless.md 67/150; evidence/explanations-raised-reliance-sources-cut-wrong.md 56/150; evidence/random-citations-raised-trust.md 65/150; evidence/render-approval-from-real-action.md 93/150; evidence/stage-file-effects-for-commit.md 83/150.

## show-checkable-evidence-not-explanations (idea; no direct record; concepts/show-checkable-evidence-not-explanations.md)
- Conflict: its statement makes sources the thing to show and treats the agent's explanation as something to avoid; review-surface/1 shows the decision, the work or action and evidence for the particular claim, explanations allowed to aid understanding while their conclusions stay claims.
- Current (38 words): "Beside agent output a person must sign off on, show what makes checking it cheaper than trusting it, such as its sources, not just the agent's explanation, which can raise acceptance of wrong output as well as right."
- Draft (38 words): "Show a person reviewing or approving agent work the decision, the work or action and evidence for the particular claim. Explanations can aid understanding, but their conclusions stay claims to check; persuasive explanations or unchecked citations can mislead."
- Display name: "Show a reviewer or approver a checkable basis, not only the agent's account" (slug kept; current "Show a signer what makes checking cheap, not the agent's explanation")
- Path: direct edit with History at the theme closeout.

## render-approval-from-real-action (technique; no direct record; evidence/render-approval-from-real-action.md)
- Conflict: its statement reads as a built, verified enforcement mechanism; the source proposes a trusted-mediation design whose prototype assumes total mediation and the trusted path rather than implementing them, with silent passes and heavy over-prompting on offline corpora and no evidence of enforcement reliability. review-surface/1 requires the trusted approval path to bind what is shown to what executes, not this design or more prompts.
- Current (34 words): "An approval dialog the agent narrates is a summary the agent writes and can be forged. Have a trusted mediator render the action shown to the person from the real action at the boundary."
- Draft (40 words): "An approval dialog the agent narrates is a summary the agent writes and can be forged. One design proposes that a trusted mediator render the shown action from the real action; its prototype assumes total mediation and the trusted path."
- Display name: "One design proposes rendering the approval from the real action via a trusted mediator" (slug kept; current "Render the approval dialog from the real action by a trusted mediator, not the agent's narration")
- Path: direct edit with History at the theme closeout.

## stage-file-effects-for-commit (technique; no direct record; evidence/stage-file-effects-for-commit.md)
- Conflict: its statement prescribes staging in place of command approval; review-surface/1 makes a staged diff or effect preview optional where suitable, with actually observed staged changes presented as observations and predicted future effects not presented as completed, and no mandatory staging system; a filesystem preview does not cover an external send.
- Current (37 words): "Approval prompts show commands, not their filesystem effects, so a routine-looking command can authorize hidden changes. Instead, stage the agent's file mutations until the user commits them, so what the user signs off is the effect itself."
- Draft (37 words): "Approval prompts can show commands rather than their file effects, so a routine-looking command can authorize hidden changes. One system stages an agent's file mutations until the user commits them; external sends cannot be staged this way."
- Display name: "One system stages an agent's file changes for the user to commit" (slug kept; current "Stage an agent's file changes and let the user commit their effects, not approve command text")
- Path: direct edit with History at the theme closeout.

## Items left unchanged
- live-runtime-values-cut-misreliance: name, statement, attachment (mixed) and Sources line already carry the small sample, editor setting and task-type limit; the governing idea's blanket Notes that no study concerns code is corrected above.

## Typed metadata (exact before and after in review/review-surface-1-metadata-2026-11-27.json)
- show-checkable-evidence-not-explanations: aliases
- show-checkable-evidence-not-explanations: relation why (to approval-counts-as-oversight-only-when-tested)
- show-checkable-evidence-not-explanations: relation why (to grade-by-world-evidence)
- show-checkable-evidence-not-explanations: Implementations line (sources/web/arxiv-2502-08554.md)
- show-checkable-evidence-not-explanations: Notes line (study scope)
- show-checkable-evidence-not-explanations: Notes line (verification cost)
- explanations-helped-only-when-checking-cheaper: name
- explanations-helped-only-when-checking-cheaper: Sources line (sources/web/arxiv-2212-06823.md)
- explanations-raised-acceptance-regardless: Sources line (sources/web/arxiv-2006-14779.md)
- explanations-raised-reliance-sources-cut-wrong: Sources line (sources/web/arxiv-2502-08554.md)
- random-citations-raised-trust: Sources line (sources/web/arxiv-2501-01303.md)
- render-approval-from-real-action: Sources line (sources/web/arxiv-2606-02668.md)
- stage-file-effects-for-commit: Sources line (sources/web/arxiv-2604-13536.md)

## JSON (drafts)
```json
[
 {
  "slug": "show-checkable-evidence-not-explanations",
  "draft": "Show a person reviewing or approving agent work the decision, the work or action and evidence for the particular claim. Explanations can aid understanding, but their conclusions stay claims to check; persuasive explanations or unchecked citations can mislead.",
  "display_name": "Show a reviewer or approver a checkable basis, not only the agent's account"
 },
 {
  "slug": "render-approval-from-real-action",
  "draft": "An approval dialog the agent narrates is a summary the agent writes and can be forged. One design proposes that a trusted mediator render the shown action from the real action; its prototype assumes total mediation and the trusted path.",
  "display_name": "One design proposes rendering the approval from the real action via a trusted mediator"
 },
 {
  "slug": "stage-file-effects-for-commit",
  "draft": "Approval prompts can show commands rather than their file effects, so a routine-looking command can authorize hidden changes. One system stages an agent's file mutations until the user commits them; external sends cannot be staged this way.",
  "display_name": "One system stages an agent's file changes for the user to commit"
 }
]
```

## Closeout queue (reviewer-accepted 2026-11-27 at b8785038; review/codex-review/review-surface-1-audit-2026-11-27.md)
- Accepted as unapplied candidates for the review-surface theme closeout only: the 3 statement drafts above, with their display names, and the 13 typed metadata entries in review/review-surface-1-metadata-2026-11-27.json, including the name-only change for explanations-helped-only-when-checking-cheaper (statement unchanged).
- Direct edits with History (3 statements; no signed or READ record): show-checkable-evidence-not-explanations, render-approval-from-real-action, stage-file-effects-for-commit. No bundle refresh; review-surface/2's citation update is already in the repo.
