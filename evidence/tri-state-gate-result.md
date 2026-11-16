---
name: "A gate returns pass, hard fail or inconclusive"
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
A test gate returns one of three results: pass, hard fail (an assertion or test error), or inconclusive (timeout, collection error, infrastructure), so harness noise never enters the fail counts.

## Sources
- notes/items/gh-msr-orchard-execcritic.md: one repo's hidden-test gate; read, not run. named-infra-failure-classes counts timeouts as failures instead
- notes/items/arxiv-org-abs-2608-13867.md: Ch 6.4: verdicts are accepted, rejected or indeterminate; indeterminate means a retry, and a pass for one version is never inherited by the next

## History
- 2026-11-16 b14: created from the ExecCritic repo
- 2026-11-16 b18: Sources line from Engineering Reliable Coding Agents; statement unchanged
