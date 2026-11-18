---
name: Qualify a mined lesson only with a replay, another checker and a refuted rival
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Move a lesson mined from transcripts through fixed states; code refuses to mark it qualified unless a replay supports it, a checker other than its author signed off, and at least one alternative explanation was rejected by a test.

## Sources
- sources/repos/mdalexandre__claude-code-lean-agents.md: scripts/ari/learn.py raises PromotionError on each missing condition (unmeasured)

## History
- 2026-11-18 b139: created from the claude-code-lean-agents repo study
