---
name: Write a behavior contract before submitting a generated test
kind: technique
attached_to:
  - {to: checker-sees-intent-not-code, as: technique}
---
Before submitting a test, the test-writing agent records a contract: entrypoint, trigger, expected output, evidence from the issue, alternative readings of the issue, and what the test deliberately does not assert.

## Sources
- notes/items/gh-msr-orchard-execcritic.md: test-agent prompt and a JSON check in one repo; the note infers it should cut false failures (unmeasured)

## History
- 2026-11-16 b14: created from the ExecCritic repo
