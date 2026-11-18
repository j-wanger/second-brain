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
- sources/repos/kenryu42__cc-safety-net.md: the bundled skill's evals include negative cases, such as how to stash staged changes, where the skill must not fire; 3 runs per case, no runner in the repo
- sources/repos/kirodotdev__KiroCrew.md: evals/README.md control prompts carry the skill's vocabulary but are not its request, pinning trigger looseness so a widened trigger fails a test

## History
- 2026-11-17 b96: created from the Skill-Use-Bench repo
- 2026-11-17 b114: Sources line from the anthropics/skills repo study
- 2026-11-17 b113: Sources line from the official Claude Code plugins repository; statement unchanged
- 2026-11-17 m-b111: merge repair: the b114 Sources line had landed under History and the History heading was doubled; layout restored, no line changed
- 2026-11-18 b135: Sources line from the cc-safety-net repo study; statement unchanged
- 2026-11-18 b135: Sources line from the KiroCrew repo study; statement unchanged
