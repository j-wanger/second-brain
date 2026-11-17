---
name: Choose tests by the user steps whose breakage hurts most
kind: technique
attached_to:
  - {to: behaviour-coverage-against-intent, as: technique}
---
To choose what to test, find the untested code whose breakage would hurt most, narrow it to one or a few units, name who uses it, write manual test steps from that user's point of view, then automate those steps.

## Sources
- notes/items/kentcdodds-com-blog-testing-implementation-details.md: the post's five-step recipe (unmeasured)

## History
- 2026-11-17 b73: created from the testing-implementation-details post
- 2026-11-17 f-b73: verifier b73 (log 11290): statement restores the recipe's second step (narrow to one or a few units); Sources line says five steps
