---
name: Run the repair agent in a detached clone and import only a clean commit
kind: technique
attached_to:
  - {to: bound-eval-sandbox-by-information, as: technique}
---
Run the agent that edits the candidate in a temporary clone with the remote removed and no eval repo beside it; fetch back only a clean, committed result and fast-forward it with an expected old value.

## Sources
- notes/items/gh-tencent-skillhone.md: SkillHone runIsolatedBenchmarkRepair; the docs say plainly this is not container-grade isolation

## History
- 2026-11-16 b24: created from SkillHone
