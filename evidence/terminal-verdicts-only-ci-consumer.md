---
name: A CI consumer acts only on terminal verdicts, in order per branch
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
A process that reacts to CI acts only on terminal verdicts (success, failure, timeout, startup failure), ignores cancelled runs, which are mostly superseded by a newer commit, and applies verdicts in order per branch.

## Sources
- notes/items/gh-max-sixty-worktrunk.md: tend-ci-failures.yaml, a per-branch group with cancel-in-progress false

## History
- 2026-11-16 b37: created from worktrunk
