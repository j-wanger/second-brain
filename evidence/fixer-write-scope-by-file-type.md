---
merged_into: scope-fixer-edits-by-file-class
name: Limit each fixer agent to the files of its kind
kind: technique
attached_to:
  - {to: green-steps-or-the-agent-cheats, as: technique}
---
Scope fixer agents by file type: a test fixer may edit only test files, so it cannot make a failing test pass by changing the production code under it.

## Sources
- notes/items/uber-com-us-en-blog-ai-code-cleanup.md: AutoClean's CI-healing stage

## History
- 2026-11-16 b40: created from Uber's AutoClean post
- 2026-11-16 m-b39: merged into scope-fixer-edits-by-file-class (older slug, same technique from the same Uber post, created by the b39 lane from the Piranha note)
