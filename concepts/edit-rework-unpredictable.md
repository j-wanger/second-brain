---
name: Whether an agent's edit will be undone was not predictable
aliases: [rework judge, regret judge]
kind: principle
parent: null
hubs:
  - {hub: wasted-model-calls, role: primary}
relations:
  - {to: deterministic-baseline-first, type: supports, why: "the judge questions did no better than size, tool and file-type baselines"}
status: dropped
demoted_to: edit-rework-unpredictable
---
Whether an agent's edit will soon be undone could not be predicted from yes/no questions to a judge, nor from edit size, tool or file type, so a rework judge is not worth building on that signal.

## Implementations
- notes/items/gh-acoyfellow-write-judge.md: write-judge tried predicting an edit undone within 10 tool calls beside its shipped test-weakening task, and did not ship it

## History
- 2026-11-17 f-fix-b67: created (verifier fix-b67, log 11001): f-b66 dropped undo-prediction-at-chance with a store_gap saying no idea covers predicting edit rework, which makes the outcome new; the finding is restored and attached here
- 2026-11-18 c: demoted to finding edit-rework-unpredictable on deterministic-baseline-first: "Could not be predicted from yes/no questions to a judge, nor from edit size" is a single negative measurement; it supports deterministic-baseline-first's "add a model call only if it beats that baseline".
