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

## History
- 2026-11-16 b39: created from the Piranha study
