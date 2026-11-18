---
name: A gate that allowed on errors let agents stop with non-compiling tests
kind: finding
attached_to:
  - {to: guard-fails-closed, as: evidence+}
---
When a mutation gate allowed the agent to stop with a warning on any error result, 6 of 8 forced C# runs wrote a non-compiling test and were allowed to stop at once.

## Sources
- sources/repos/keyboardsamurai__mutagate.md: ADR 0002; the fix blocks agent-caused errors once and still fails open on infrastructure errors, since blocking every error got agents stuck on build races (unmeasured); one language, 8 runs

## History
- 2026-11-18 b135: created from the mutagate repo study
