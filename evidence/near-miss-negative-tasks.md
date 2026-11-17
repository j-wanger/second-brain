---
name: Test over-triggering with near-miss tasks that must not use the skill
kind: technique
attached_to:
  - {to: separate-retrieval-from-use, as: technique}
---
Add negative tasks close in topic to a skill that should not use it; any access to the skill's content scores trigger 0 (over-triggered), and avoiding it scores 1.

## Sources
- sources/repos/JinyiHan99__Skill-Use-Bench.md: score_trace.py task_kind negative; a Slack-related briefing task for non-engineers as the near miss

## History
- 2026-11-17 b96: created from the Skill-Use-Bench repo
