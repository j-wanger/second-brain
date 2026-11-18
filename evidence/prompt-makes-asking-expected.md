---
name: "Agents ask only when the prompt makes asking expected"
kind: technique
attached_to:
  - {to: ask-before-acting-when-ambiguous, as: technique}
---
A way to ask is not enough, since agents rarely ask unless the prompt says the task may be incomplete. How well they tell vague tasks from complete ones differs by model.

## Sources
- notes/items/arxiv-org-abs-2502-13069.md: the interaction prompt says the issue is incomplete and to ask specific non-code questions first, at most three times; one model also needed a mandatory clarification phase
- sources/repos/scaleapi__lhaw.md: varies the perceived cost of asking through user personas appended to the system prompt, from a supervisor waiting to help to a busy executive (unmeasured in the repo)

## History
- 2026-11-18 c: demoted from idea prompt-makes-asking-expected: Opens 'Applied to getting the question asked': saying in the prompt 'the task may be incomplete' is a specific way to carry out 'raise the gap as one question' in ask-before-acting-when-ambiguous.
