---
name: "A hand-kept flaky-test list held entries linked to old issues"
kind: finding
attached_to:
  - {to: exceptions-retire-by-check, as: evidence+}
---
One project's hand-kept test status file held 23 PASS,FLAKY and 54 SKIP entries, each under an issue link; the oldest linked issue is about five years old (inferred from its number). One snapshot; growth not measured.

## Sources
- notes/items/gh-nodejs-node-blob-main-test-common-index-js.md: Node test/parallel/parallel.status; age inferred from the issue number

## History
- 2026-11-16 b28: created, from Node's test status files
- 2026-11-16 f-b28: name and statement limited to the snapshot (verifier b28, log 3639): the note gives one oldest issue, its age inferred, and a single snapshot, so no growth was measured
