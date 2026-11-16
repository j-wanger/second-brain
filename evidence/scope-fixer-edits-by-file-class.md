---
name: Let each fixer agent edit only its own class of files
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
  - {to: green-steps-or-the-agent-cheats, as: technique}
---
Give each fixer agent edit rights only to its own file class, such as a test fixer to test files, so it cannot make a failing test pass by changing the production code under it.

## Sources
- notes/items/gh-uber-piranha.md: AutoClean fixers, from Uber's post; stated reason, no measurement
- notes/items/uber-com-us-en-blog-ai-code-cleanup.md: AutoClean's CI-healing stage

## History
- 2026-11-16 b39: created from the Piranha study
- 2026-11-16 m-b39: merged fixer-write-scope-by-file-type (b40 lane duplicate: same technique from the same Uber AutoClean post, which the Piranha note cites); its Sources line moved here
