---
name: "Whether an agent's edit will be undone was not predictable"
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
Whether an agent's edit will soon be undone could not be predicted from yes/no questions to a judge, nor from edit size, tool or file type, so a rework judge is not worth building on that signal.

## Sources
- notes/items/gh-acoyfellow-write-judge.md: write-judge tried predicting an edit undone within 10 tool calls beside its shipped test-weakening task, and did not ship it

## History
- 2026-11-18 c: demoted from idea edit-rework-unpredictable: "Could not be predicted from yes/no questions to a judge, nor from edit size" is a single negative measurement; it supports deterministic-baseline-first's "add a model call only if it beats that baseline".
