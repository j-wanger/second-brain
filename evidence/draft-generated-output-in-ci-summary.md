---
name: Print a draft of generated output into the CI summary
kind: technique
attached_to:
  - {to: note-what-the-record-lacks, as: technique}
---
Pipe a draft build of a generated file into the CI job summary, so reviewers see the generated result while nothing generated is committed.

## Sources
- notes/items/gh-twisted-towncrier.md: towncrier's own ci.yml pipes build --draft into the job summary

## History
- 2026-11-16 b38: created from the towncrier study
