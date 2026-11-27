# verification/3: governing-idea rewordings and metadata inventory (2026-11-26)
Drafts for the reviewer's review, not applied. Source: sources/owner/2026-11-26-walkthrough-verification-3-check-forms.md (owner answer "Yes"). Reading basis: review/codex-review/verification-3-preread-2026-11-26.json (all 28 filed main texts and annotations: 4 ideas, 15 findings, 9 techniques, plus three existing research notes); no primary-study reproduction. All four governing ideas are unsigned, so each is a direct edit with History at the verification theme closeout.

## checker-kind-follows-the-spec-form (unsigned; no direct record, not covered by any agreed bundle)
- Conflict: its statement splits checks exclusively by spec form (one expected output suits examples, a relation needs property checks over generated inputs); verification/3 combines examples, broader rules and sequence checks where useful, and says neither one expected answer nor a general rule makes the other unnecessary. The recorded 'only a property oracle could catch' wording does not justify an exclusive split: known expected results can also catch wrong outputs.
- Current (31 words): "Choose a checker by how correctness can be stated: one expected output per input suits example tests, while a relation that must hold across inputs needs property checks over generated inputs."
- Draft (38 words): "Choose checks by what must be established: examples for known cases, broader rules for behaviour across many inputs, sequence checks where order and state matter. They complement each other; one expected answer does not make broader checks unnecessary."
- Display name: "Combine example, rule and sequence checks by what must be shown" (slug kept; current "Choose example tests or property checks by how correctness can be stated").
- Path: direct edit with History at the theme closeout.

## check-properties-over-the-trace (unsigned; no direct record, not covered by any agreed bundle)
- Conflict: its statement prescribes stating each property over successive states and checking it on the recorded run; verification/3 inspects enough of the sequence by a targeted interaction test, a suitable live monitor or a recorded sequence, with no complete transcript or temporal-logic system automatically required.
- Current (38 words): "Applied to behaviour that unfolds across an interaction, such as where focus goes after a dialog opens: a check of one snapshot cannot see it. State each property over successive states and check it on the recorded run."
- Draft (40 words): "Applied to behaviour that unfolds across an interaction, such as where focus goes after a dialog opens: a check of one snapshot cannot see it. Inspect enough of the sequence, by a targeted test, a monitor or a recorded run."
- Display name: "Check behaviour that unfolds over an interaction across its sequence, not a snapshot" (slug kept; current "Check behaviour that unfolds over an interaction on the trace, not a snapshot").
- Path: direct edit with History at the theme closeout.

## judge-criteria-over-judge-model (unsigned; no direct record, not covered by any agreed bundle)
- Conflict: its statement says spend the strong model on the criteria, and its name makes criteria the only determinant; verification/3 chooses the judge and its criteria together by performance on the intended work and requires no separate model, rubric file or stronger model to write every rubric.
- Current (38 words): "Applied to a model judge: in one study, criteria written by a strong model with the repository in view made judging more accurate and stable, while the judge model mattered little. Spend the strong model on the criteria."
- Draft (39 words): "Applied to a model judge: in one study, criteria written by a strong model with the repository in view made judging more accurate and stable, while the judge model mattered little. Choose judge and criteria together by measured performance."
- Display name: "A model judge's criteria can matter more than its model" (slug kept; current "A model judge is only as good as the criteria it is given").
- Path: direct edit with History at the theme closeout.

## batch-judgments-by-shared-evidence (unsigned; no direct record, not covered by any agreed bundle)
- Conflict: its statement allows one judging call only for criteria needing the same evidence; verification/3 makes shared evidence a useful reason to group, not the only permissible arrangement, and checks grouping for dropped, duplicated or concealed requirements.
- Current (34 words): "When a model judges many criteria, put several in one judging call only if they need the same evidence: that shares the inspection cost, while batching an arbitrary set dilutes attention and lowers accuracy."
- Draft (37 words): "When a model judges many criteria, grouping those that need the same evidence can share the inspection cost; batching an arbitrary set can dilute attention. Keep a clear result per requirement, and split when grouping hides omissions."
- Display name: "Group judgments that share evidence when each result stays clear" (slug kept; current "Batch judgments only when they need the same evidence").
- Path: direct edit with History at the theme closeout.

## Compatible, unchanged
- checker-kind-follows-the-spec-form's relation to union-of-checkers-catches-more, check-properties-over-the-trace's to evaluate-memory-over-time, batch-judgments-by-shared-evidence's to generation-unit-size-matters and the reverse relation from generation-unit-size-matters are descriptive and compatible.
- judge-criteria-over-judge-model's relation to checker-sees-intent-not-code is already in the verification/2 inventory (review/verification-2-metadata-2026-11-26.json) and is not repeated.

## Metadata inventory (exact before and after, each before string verified once in its file)

| idea | field | before | after |
|---|---|---|---|
| checker-kind-follows-the-spec-form | relation why (to deterministic-baseline-first) | this one which code check fits the form of the spec | this one which checks, combined where useful, fit what must be shown |

## Bundle refreshes at the closeout
- None: no agreed decision bundle includes these ideas.

## Closeout queue (reviewer-accepted 2026-11-26 at e657fc93; review/codex-review/verification-3-audit-2026-11-26.md)
- Accepted as unapplied candidates: the four drafts above (38, 40, 39 and 37 words) and the one metadata entry in review/verification-3-metadata-2026-11-26.json. All four ideas are unsigned: direct edits with History at the closeout.
- judge-criteria-over-judge-model's relation to checker-sees-intent-not-code is queued once, in the verification/2 inventory.
- No bundle refresh from verification/3; the queued refreshes remain map/1, map/2 and agent-boundaries/5.
