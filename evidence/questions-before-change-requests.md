---
name: Answer review questions before acting on change requests
kind: technique
attached_to:
  - {to: checks-judged-by-action, as: technique}
---
Classify each review annotation by a fixed rule: one containing '??' or starting 'explain' or 'what is' is a question. Answer questions first for the reviewer to annotate, and hold code changes from the same batch until they are done.

## Sources
- notes/items/gh-umputun-revdiff.md: revdiff SKILL.md lines 205-230

## History
- 2026-11-17 b75: created from revdiff
- 2026-11-17 f-b75: moved from ask-before-acting-when-ambiguous to checks-judged-by-action beside label-review-comment-severity (verifier b75, log 11639): it classifies the reviewer's annotations, not the agent's own questions
