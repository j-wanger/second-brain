---
name: A host ignored another host's no-implicit-invocation flag
kind: finding
attached_to:
  - {to: check-a-setting-by-its-effect, as: evidence+}
---
A skill marked not to be invoked implicitly, by a flag only one host reads, was picked unprompted from its description by another host's agent in its one run; it stayed read-only, and a plain question did not trigger it.

## Sources
- sources/repos/MrZoyo__deslop-GPT.md: evals/runtime-controls, Claude Code with Haiku 4.5; 3 calls, one run per case, no without-skill baseline

## History
- 2026-11-17 b99: created from the deslop repo study
