---
name: Write a behavior contract before submitting a generated test
kind: technique
attached_to:
  - {to: checker-sees-intent-not-code, as: technique}
---
Before submitting a test, the test-writing agent records a contract: entrypoint, trigger, expected output, evidence from the issue, alternative readings of the issue, and what the test deliberately does not assert.

## Sources
- notes/items/gh-msr-orchard-execcritic.md: test-agent prompt and a JSON check in one repo; the note infers it should cut false failures (unmeasured)
- sources/repos/MSR-Orchard__execcritic.md: second study of the repo: the contract also names exact test nodes, and the harness rejects file- or suite-level selectors

## History
- 2026-11-16 b14: created from the ExecCritic repo
- 2026-11-17 b98: Sources line from a second ExecCritic repo study
