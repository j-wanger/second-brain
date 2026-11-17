---
name: Ask every applicable policy in one request of isolated questions
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Compile every applicable policy into one model request whose questions are judged in parallel and in isolation against the same state, so the set costs one round trip; calls to known side-effect-free tools skip the model entirely.

## Sources
- sources/repos/FailproofAI__failproofai.md: compile.ts; the authors say adding questions barely changes latency; unmeasured beyond the timeout study

## History
- 2026-11-17 b93: created from the failproofai repo study
