---
name: A missing selection input is an error; a blank one is a deliberate run-all
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
Treat a missing test-selection snapshot as an error, but a deliberately blank one as run everything, and print the chain from each changed input to each selected test.

## Sources
- notes/items/mill-build-org-blog-3-selective-testing-html.md: Mill SelectiveExecutionModule and selective.resolveTree

## History
- 2026-11-16 b39: created from Mill's selective-testing post
