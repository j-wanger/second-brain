---
name: The slowest agent lanes had more build rounds
kind: finding
attached_to:
  - {to: count-feedback-rounds, as: evidence+}
---
The slowest quarter of 55 agent work lanes had a median of 5 build starts per lane against 2 for the rest, and a median of 2 land attempts against 1.

## Sources
- notes/items/engineering-fb-com-2022-11-16-culture-meta-code-review-time-improving.md: build starts may include resumes, so rework as the cause is inferred, not settled

## History
- 2026-11-16 b44: created from Meta's code review time post and NudgeBot paper; round counts separated slow lanes from fast ones
