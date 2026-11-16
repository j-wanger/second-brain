---
name: "A gate returns pass, hard fail or inconclusive"
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
A test gate returns one of three results: pass, hard fail (an assertion or test error), or inconclusive (timeout, collection error, infrastructure), so harness noise never enters the fail counts.

## Sources
- notes/items/gh-msr-orchard-execcritic.md: one repo's hidden-test gate; read, not run. named-infra-failure-classes counts timeouts as failures instead

## History
- 2026-11-16 b14: created from the ExecCritic repo
