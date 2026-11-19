---
name: Tune a skill's routing description on labelled trigger queries
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
Tune the one-line description that decides loading on about 20 labelled queries (half should-trigger, half near-miss should-not), 3 runs each, trigger threshold 0.5, a fixed 60/40 train/validation split, and keep the iteration with the best validation rate.

## Sources
- notes/items/gh-agentskills-agentskills.md: Agent Skills eval guidance; no measured results reported
- sources/repos/anthropics__claude-plugins-official.md: the skill-creator plugin's description optimizer; 60/40 split, 3 runs per query, up to 5 rewrites
- sources/repos/agentskills__agentskills.md: optimizing-descriptions guide; about 20 queries, 8-10 should trigger, near-miss negatives, 3 runs, threshold 0.5, 60/40 split; no measured results
- sources/repos/anthropics__skills.md: skill-creator run_loop.py: split stratified by should_trigger, 3 runs per query, threshold 0.5, up to 5 iterations, best by held-out test score
- notes/items/gh-anthropics-skills.md: skill-creator: a trigger counts when the first tool call loads the skill; the improver sees train failures with test scores stripped; up to 5 iterations
- sources/repos/bmad-code-org__BMAD-METHOD.md: BMAD-METHOD description optimizer, same procedure; improver also sees earlier attempts
- sources/repos/skillberry-ai__cap-evolve.md: skills/capabilities/skill-package/scripts/trigger_eval.py: should and should-not queries split 60/40 by seed, each judged 3 times; keep the best held-out score, never train

## History
- 2026-11-16 b10: created from the Agent Skills spec
- 2026-11-16 b31: Sources line from anthropics/skills; statement unchanged
- 2026-11-17 b107: Sources line from the Skill-Usage repo
- 2026-11-17 b111: Sources line from the Agent Skills repo study; statement unchanged
- 2026-11-17 b113: Sources line from the official Claude Code plugins repository; statement unchanged
- 2026-11-17 b114: Sources line from the anthropics/skills repo study
- 2026-11-17 f-b107: Skill-Usage Sources line removed (verifier b107, log 15338): the vendored skill-creator is already cited from its own repository (gh-anthropics-skills)
- 2026-11-17 m-b111: merge repair: the Skill-Usage Sources line that f-b107 removed came back through the lane union merge; removed again, layout restored
- 2026-11-17 b117: Sources line from the BMAD-METHOD repo study
- 2026-11-18 b156: Sources line from the cap-evolve repo study
- 2026-11-19 b169: moved from keep-loaded-context-small to tool-interface-is-context (consolidation): tunes the description on held-out queries
