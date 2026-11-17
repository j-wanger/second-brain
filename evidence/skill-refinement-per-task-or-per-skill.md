---
name: Refine skills per task by attempting it, or once per skill by self-made tests
kind: technique
attached_to:
  - {to: self-correction-needs-external-signal, as: technique}
---
Per task: an agent attempts the task with retrieved skills, notes which parts helped or misled, and composes new skills rather than copying. Per skill: improve each skill once with self-generated test queries and A/B tests, then reuse it.

## Sources
- sources/repos/UCSB-NLP-Chang__Skill-Usage.md: query_specific_refinement.py (one iteration, no verifier access) and query_agnostic_refinement.py (skill-creator method, per-model cache)

## History
- 2026-11-17 b107: created from the Skill-Usage repo study
