---
name: Inject a reminder only when the prompt names the work it concerns
kind: technique
attached_to:
  - {to: memory-timing-schedule, as: technique}
---
A prompt-submit hook adds a guidance line, such as how to run the tests, only when the user's prompt contains a matching keyword (modify, update, change, fix, add), instead of keeping it in context all the time.

## Sources
- sources/repos/eqtylab__cupcake.md: examples/fixtures/context_injection.rego

## History
- 2026-11-17 b123: created from the cupcake repo study
