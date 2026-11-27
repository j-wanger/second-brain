# verification/2: governing-idea rewordings and metadata inventory (2026-11-26)
Drafts for the reviewer's review, not applied or filed. Source: sources/owner/2026-11-26-walkthrough-verification-2-checkers-and-context.md (owner answer "Agreed"). Reading basis: review/codex-review/verification-2-preread-2026-11-26.json (the targeted 82-of-380 preread: all 10 governing ideas, 51 findings, 21 techniques); no claim of reading all 380 items or reproducing primary sources. Signed ideas go through ./sb propose and owner acceptance at the verification theme closeout; unsigned ones are direct edits with History then. Signed records are preserved until then.

## independent-verifier (signed 2026-11-16T03:45:50.114Z)
- Conflict: its statement bars the maker from any judging of its own work and measures the checker only by false passes, called the costliest error; verification/2 lets the maker test and review its own work while keeping required independent acceptance, and judges arrangements by wrong work accepted and correct work rejected, weighed by consequences.
- Current (38 words): "Whoever judges whether work is right, including whether it is done, should not be the one who made it. Measure the checker by how often it passes wrong work, the costliest error since it stops the loop early."
- Draft (39 words): "Where independent acceptance is required, whoever judges the work did not make it; the maker's own checks do not replace that. Measure a checker by the wrong work it passes and the correct work it rejects, weighed by consequences."
- Display name: "Required acceptance is independent of the maker" (slug kept; current "The checker must be independent of the maker").
- Path: ./sb propose (signed rewording), owner acceptance, pull at the theme closeout.

## union-of-checkers-catches-more (signed 2026-11-17T12:16:24.165Z)
- Conflict: its statement says always run several differently built checkers; verification/2 adds, repeats or replaces reviewers only when the improvement justifies the full cost, delay and false alarms, and requires no several models for every task.
- Current (37 words): "Checkers built by different methods, such as test writers or reviewers, miss different cases, so their union catches more than the best one alone. Run several built differently and combine their findings, rather than only tuning one."
- Draft (38 words): "Checkers built by different methods, such as test writers or reviewers, can miss different cases, so a union can catch more than the best one. Add one when its measured gain justifies the cost, delay and false alarms."
- Display name: kept.
- Path: ./sb propose (signed rewording), owner acceptance, pull at the theme closeout.

## checker-sees-intent-not-code (signed 2026-11-16T21:23:25.253Z)
- Conflict: its statement says give the checker intent and interface only, and that reading the code encodes its bugs; verification/2 allows implementation details to help understand behaviour, find missed cases or investigate failures, while expectations come from the requirements and independently justified evidence, with no blanket ban on reading code.
- Current (40 words): "A test writer or oracle shaped by the implementation, by reading it or by dropping or repairing tests that fail on it, encodes the code's bugs. Give it intent and interface; warning that code may be buggy does not help."
- Draft (39 words): "A test writer or oracle shaped by the implementation, by copying its behaviour or repairing failing tests to match it, can encode its bugs. Take expectations from requirements and independently justified evidence; reading code alone does not establish intent."
- Display name: "A checker shaped by the code can inherit its bugs" (slug kept; current "A checker that reads the code inherits its bugs").
- Path: ./sb propose (signed rewording), owner acceptance, pull at the theme closeout.

## scope-model-reviewer-to-narrow-checks (unsigned; no direct record, not covered by any agreed bundle)
- Conflict: its statement prescribes narrow checks instead of an open request; verification/2 says narrow checks can improve focus while someone must still cover relevant interactions, completeness and the overall outcome.
- Current (17 words): "Scope a model code reviewer to narrow, named checks rather than an open request to review everything."
- Draft (26 words): "Narrow, named checks can focus a model code reviewer better than an open request, but someone must still cover interactions, completeness and the overall intended outcome."
- Display name: "Narrow checks focus a model reviewer; the whole outcome still needs cover" (slug kept; current "Give a model reviewer narrow checks, not open review").
- Path: direct edit with History at the theme closeout.

## generated-test-oracles-fail-last (unsigned; no direct record, not covered by any agreed bundle)
- Conflict: its display name prescribes building test generation as a pipeline; verification/2 makes generation pipelines an option when useful, not a mandatory step and its statement opens with an unqualified general improvement claim from one study.
- Current (33 words): "Model test generation works better as a pipeline (intent summary, repair, survivor feedback) than one prompt; the authors rank the summary first and survivor feedback last. Most unrepairable generated tests had wrong oracles."
- Draft (36 words): "In one study, model test generation worked better as a pipeline (intent summary, repair, survivor feedback) than one prompt; the authors rank the summary first and survivor feedback last. Most unrepairable generated tests had wrong oracles." (only the opening bounded to its study; the remaining details kept as bounded evidence, no mandatory recipe)
- Display name: "Test generation can benefit from a pipeline" (slug kept; current "Generated tests fail last at the oracle, so build test generation as a pipeline").
- Path: direct edit with History at the theme closeout.

## plan-tests-before-test-code (unsigned; no direct record, not covered by any agreed bundle)
- Conflict: its statement prescribes a test plan before test code; verification/2 makes test plans an option when useful, not a mandatory step for every test.
- Current (39 words): "Have a model that writes tests first list its intended tests, each with a category, inputs and expected value, then write the test code. In one study this left fewer broken tests; whether it catches more bugs is unclear."
- Draft (38 words): "A model that writes tests can first list its intended tests, each with a category, inputs and expected value, then write the code. In one study this left fewer broken tests; its gain in bugs caught is unclear."
- Display name: "Planning tests before test code can leave fewer broken tests" (slug kept; current "Plan the intended tests before writing test code").
- Path: direct edit with History at the theme closeout.

## gather-facts-blind-to-the-goal (unsigned; no direct record, not covered by any agreed bundle)
- Conflict: its statement hides what the task wants to build from the researcher; verification/2 says factual research may benefit from withholding a preferred answer or hypothesis while still receiving the scope and context it needs.
- Current (34 words): "Applied to gathering facts for a task: keep the agent that gathers them from seeing what the task wants to build, so its findings describe what is, not what the task hopes is true."
- Draft (35 words): "Applied to gathering facts for a task: withholding a preferred answer or hypothesis from the agent gathering them can keep its findings about what is, while it still gets the scope and context it needs."
- Display name: "Fact gathering can benefit from withholding a preferred answer" (slug kept; current "Keep fact-gathering blind to the goal it serves").
- Path: direct edit with History at the theme closeout.

## Compatible, unchanged
- rerun-one-checker-and-merge, failures-correlate-across-models and diff-only-review-misses-outside-knowledge state bounded findings compatible with verification/2 (reruns can find more and can add false alarms; models fail the same tasks, so a different model is not independence by itself; a diff-only reviewer misses outside knowledge, fitting the surrounding-context rule).
- Other incoming relations to these ideas (cheapen-mechanics-not-judgment, critique-before-agreeing, grow-the-harness-from-agent-asks, hacks-spread-between-agents, measure-labeller-agreement, remeasure-checker-on-change, score-final-state, single-writer-agents, vary-what-should-not-matter-to-a-judge, checker-kind-follows-the-spec-form, mix-models-only-of-comparable-quality, same-model-swarms-fail-together, run-the-change-to-verify, revise-self-tests-or-code, repaired-variants-as-differential-oracle, diff-only-review-misses-outside-knowledge) are descriptive and compatible. The relation from review-checks-correctness-not-need to independent-verifier is already in the verification/1 inventory.
- checker-states-input-domain is excluded: its concept file is status dropped (demoted to an evidence or technique record), an archival record whose live counterpart carries no relation to checker-sees-intent-not-code; retired history is not rewritten.

## Metadata inventory (relation strings that still state the replaced rule; exact before and after, each before string verified once in its file)

| idea | field | before | after |
|---|---|---|---|
| gather-facts-blind-to-the-goal | relation why (to checker-sees-intent-not-code) | there the code is hidden from the test writer, here the task is hidden from the researcher | there expectations are grounded in requirements and justified evidence, not taken from the code alone; here a preferred answer is withheld from the researcher |
| optimizer-prompts-omit-measurement | relation why (to gather-facts-blind-to-the-goal) | there the task's goal is hidden from a researcher | there a preferred answer is withheld from a researcher |
| union-of-checkers-catches-more | relation why (to independent-verifier) | a union of checkers lowers how often wrong work passes every check | a union of checkers can lower how often wrong work passes every check |
| judge-criteria-over-judge-model | relation why (to checker-sees-intent-not-code) | that idea is about hiding the code | that idea is about grounding expectations in requirements and justified evidence rather than in the code alone |
| limits-outside-the-agent | relation why (to independent-verifier) | as the maker does not judge its own work | as the maker's own checks do not replace required independent acceptance |

## Bundle refreshes at the closeout
- decision:agent-boundaries/5: limits-outside-the-agent
Each listed agreed bundle includes an idea whose revision these candidates would change; re-record it with an exact reviewed bundle refresh at the closeout, its policy unchanged and no new approvals invented.

## Closeout queue (reviewer-accepted 2026-11-26 at f416b8e9; review/codex-review/verification-2-audit-2026-11-26.md)
- Accepted as queued candidates: the seven drafts above (39, 38, 39, 26, 36, 38 and 35 words) and the five metadata entries in review/verification-2-metadata-2026-11-26.json. Nothing is applied or filed now.
- Signed (./sb propose, owner acceptance, export, pull at the closeout; direct records intact until then): independent-verifier, union-of-checkers-catches-more, checker-sees-intent-not-code. Unsigned (direct edits with History at the closeout): scope-model-reviewer-to-narrow-checks, generated-test-oracles-fail-last, plan-tests-before-test-code, gather-facts-blind-to-the-goal.
- Bundle refresh at the closeout: decision:agent-boundaries/5 (via limits-outside-the-agent), exact reviewed refresh, policy unchanged and no new approvals invented. The dropped checker-states-input-domain stays unchanged.

## Closeout note (2026-11-26)
- scope-model-reviewer-to-narrow-checks: applied at the closeout as "Narrow named checks can focus a model reviewer better than an open request; interactions, completeness and intended outcome still need covering." (21 words), shortened from the draft above to meet the 250-word body cap; reviewer-accepted; review/verification-closeout-reconciliation-2026-11-26.md section 6.
