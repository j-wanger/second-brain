---
name: On context overflow, roll back the newest turns and demand a compaction
kind: technique
attached_to:
  - {to: learn-the-context-policy, as: technique}
---
On overflow, do not end the run: drop the newest turns until there is room, demand a compaction, and name the commands whose output overflowed so the agent reruns them with less output. Widen the margin after 3 ignored rollbacks.

## Sources
- sources/repos/facebookresearch__context-language-models.md: clm_harness/utils/budget.py, max_num_retry_on_limit and _ROLLBACK_ESCALATE_AFTER (unmeasured)

## History
- 2026-11-17 b125: created from the Context Language Models repo study
