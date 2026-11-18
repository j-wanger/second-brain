---
name: Ask every applicable policy in one request of isolated questions
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Compile every applicable policy into one model request whose questions are judged in parallel and in isolation against the same state, so the set costs one round trip; calls to known side-effect-free tools skip the model entirely.

## Sources
- sources/repos/FailproofAI__failproofai.md: compile.ts; the authors say adding questions barely changes latency; unmeasured beyond the timeout study
- sources/repos/coldteadotai__abide.md: all in-scope rules go in one judge call, grouped by the files each rule's scope matches so no rule sees an out-of-scope file

## History
- 2026-11-17 b93: created from the failproofai repo study
- 2026-11-17 b119: Sources line from the Abide repo study; statement unchanged
