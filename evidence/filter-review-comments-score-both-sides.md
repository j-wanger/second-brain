---
name: Filter generated review comments, then score kept and dropped ones apart
kind: technique
attached_to:
  - {to: checks-judged-by-action, as: technique}
---
Pass generated review comments through a model filter that drops comments describing the change, restating obvious facts, praising, or asking whether changes are intentional; the scorer reports precision and recall separately for retained and excluded comments.

## Sources
- sources/repos/mozilla__bugbug.md: suggestion_filtering/prompts.py and code_review/scorer.py; no result in the note

## History
- 2026-11-18 b143: created from the bugbug repo study
