---
name: "Accept an agent-proposed check only if it kills mutants"
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Accept an agent-proposed acceptance property only if, run as a test, it kills mutants of the skill; a missing engine, crash or zero mutants block it, and determinism is refused. This proves the check non-vacuous, not correct.

## Sources
- sources/repos/veriker__relyable.md: relyable/skills/anti_vacuity.py (unmeasured)

## History
- 2026-11-18 b162: created from the relyable repo study; measures whether the check would pass wrong work
