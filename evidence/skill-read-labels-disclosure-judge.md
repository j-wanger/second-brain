---
name: Label a skill-disclosure judge by which skills the model then read
kind: technique
attached_to:
  - {to: checks-judged-by-action, as: technique}
---
Log each skill-file read against the judge's choice of which skills to show: a hidden skill the model read anyway is a miss, a shown skill it read is a hit, so labels come from real work with no marking.

## Sources
- sources/repos/qybaihe__mu.md: kyrn/docs/features/skill-refresh.md; a read is not proof the skill was needed (unmeasured)

## History
- 2026-11-18 f-b151: created, verifier b151 (log 20187): split from announce-skill-changes-as-message, whose idea is keeping the prompt prefix stable
