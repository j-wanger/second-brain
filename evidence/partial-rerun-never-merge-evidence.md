---
name: Rerun failed files while iterating; never count a partial rerun at merge
kind: technique
attached_to:
  - {to: freeze-accepted-stages, as: technique}
  - {to: bind-check-to-hash, as: technique}
---
While iterating, rerun only the files that failed; before review, run the full selection once. A partial rerun is never evidence for merging.

## Sources
- notes/items/nodejs-org-api-test-html.md: proposed by the note for builder rounds; passes only if logs show rounds spent rerunning green files (unmeasured)

## History
- 2026-11-16 b39: created from the Node.js test runner docs
