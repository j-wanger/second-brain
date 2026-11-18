---
name: Test over-triggering with near-miss tasks that must not use the skill
kind: technique
attached_to:
  - {to: separate-retrieval-from-use, as: technique}
---
Add negative tasks close in topic to a skill that should not use it; any access to the skill's content scores trigger 0 (over-triggered), and avoiding it scores 1.

## Sources
- sources/repos/JinyiHan99__Skill-Use-Bench.md: score_trace.py task_kind negative; a Slack-related briefing task for non-engineers as the near miss
- sources/repos/anthropics__claude-plugins-official.md: skill-creator says should-not-trigger queries must share keywords with the skill, not be obviously irrelevant
- sources/repos/anthropics__skills.md: skill-creator: 8-10 should-not-trigger queries, the most valuable being near-misses sharing keywords with the skill but needing something else

## History
- 2026-11-17 b96: created from the Skill-Use-Bench repo
- 2026-11-17 b114: Sources line from the anthropics/skills repo study
- 2026-11-17 b113: Sources line from the official Claude Code plugins repository; statement unchanged
- 2026-11-17 m-b111: merge repair: the b114 Sources line had landed under History and the History heading was doubled; layout restored, no line changed
