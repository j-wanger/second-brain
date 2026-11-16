---
name: A global approver reads only the anomalies of a mass change
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
  - {to: review-only-the-anomalies, as: technique}
---
For a mass change, a global approver auto-approves edits matching the expected pattern and reads only the anomalies, because local owners trust the change's author too much.

## Sources
- notes/items/sourcegraph-com-blog-large-scale-code-changes.md: Google SWE book ch. 22, as summarised in the note (unmeasured)
- notes/items/abseil-io-resources-swe-book-html-ch22-html.md: the chapter itself: pattern-based tooling approves shards matching expectations; the approver reads only odd ones such as merge conflicts or tool faults

## History
- 2026-11-16 b12: created from Sourcegraph's large-scale changes post
- 2026-11-16 b32: Sources line added from the Google SWE book ch. 22; also attached to review-only-the-anomalies
