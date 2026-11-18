---
name: Revising a skill from execution traces beat a one-shot skill
kind: finding
attached_to:
  - {to: self-correction-needs-external-signal, as: evidence+}
---
Revising a skill for up to 3 rounds from execution traces under a fixed verifier raised success to 61.63%, against 36.05% with no skill and 39.53% with a one-shot generated skill.

## Sources
- sources/repos/zealgoswami-lab__skillreducer.md: SkillRevise paper table restated in docs and marked approximate; not reproduced by this reimplementation

## History
- 2026-11-18 b165: created from the skillreducer reimplementation repo study
- 2026-11-18 f-b165: re-attached from feedback-names-the-failure to self-correction-needs-external-signal (verifier b165, log 21805): the comparison is verifier-checked revision against no revision, not named feedback against a bare pass rate
