---
name: A global approver reads only the anomalies of a mass change
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
For a mass change, a global approver auto-approves edits matching the expected pattern and reads only the anomalies, because local owners trust the change's author too much.

## Sources
- notes/items/sourcegraph-com-blog-large-scale-code-changes.md: Google SWE book ch. 22, as summarised in the note (unmeasured)

## History
- 2026-11-16 b12: created from Sourcegraph's large-scale changes post
